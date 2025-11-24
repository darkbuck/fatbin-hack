#!/usr/bin/env python3

import os
from argparse import Action, ArgumentParser

from elftools.elf.elffile import ELFFile
from elftools.construct import (UBInt8, UBInt16, UBInt32, UBInt64, ULInt8,
                                ULInt16, ULInt32, ULInt64, SBInt32, SLInt32,
                                SBInt64, SLInt64, Struct, Array, Enum, Padding,
                                BitStruct, BitField, Value, String, CString,
                                Switch, Field)


def check_fatbin(filename, verbose=False):
  fatbin_hdr = Struct("fatbin_header", Array(4, ULInt8("Magic")),
                      ULInt16("Version"), ULInt16("HeaderSize"),
                      ULInt64("FatbinarySize"))
  fatbin_entry = Struct("fatbin_entry", ULInt16("EntryKind"),
                        ULInt16("Reserved"), ULInt32("EntrySize"),
                        ULInt64("DataSize"))
  with open(filename, "rb") as file:
    elffile = ELFFile(file)
    for idx, s in enumerate(elffile.iter_sections()):
      if s.is_null():
        continue
      if s.name != "__nv_relfatbin" and s.name != ".nv_fatbin":
        continue
      data = s.data()
      # Check fatbin magic
      if data[:4] != b"\x50\xed\x55\xba":
        continue
      h = fatbin_hdr.parse(data)
      offset = h["HeaderSize"]
      index = 1
      while offset < len(data):
        e = fatbin_entry.parse(data[offset:])
        print("Entry", index, e)
        entry_size = e["EntrySize"]
        data_size = e["DataSize"]
        with open("entry.{}".format(index), "wb") as f:
          f.write(data[offset:offset + entry_size])
        with open("data.{}".format(index), "wb") as f:
          f.write(data[offset + entry_size + 0:offset + entry_size + data_size])
        offset += entry_size + data_size
        index += 1
      return True
  return False


def main():
  parser = ArgumentParser(description="")
  parser.add_argument("file", nargs="+", help="FATBIN ELF file")

  args = parser.parse_args()
  for f in args.file:
    if check_fatbin(f):
      print(f, "has fat-binary")


if __name__ == "__main__":
  main()
