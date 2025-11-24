# Insights of CUDA Fatbin

## Example Output

The detailed example output is illustrated as follows:

```
+ ar xv /usr/local/cuda/lib64/libcudadevrt.a
x - cuda_device_runtime.o
+ cuobjdump -xelf all cuda_device_runtime.o
Extracting ELF file    1: cuda_device_runtime.1.sm_50.cubin
Extracting ELF file    2: cuda_device_runtime.2.sm_52.cubin
Extracting ELF file    3: cuda_device_runtime.3.sm_60.cubin
Extracting ELF file    4: cuda_device_runtime.4.sm_61.cubin
Extracting ELF file    5: cuda_device_runtime.5.sm_70.cubin
Extracting ELF file    6: cuda_device_runtime.6.sm_75.cubin
Extracting ELF file    7: cuda_device_runtime.7.sm_80.cubin
Extracting ELF file    8: cuda_device_runtime.8.sm_86.cubin
Extracting ELF file    9: cuda_device_runtime.9.sm_89.cubin
Extracting ELF file   10: cuda_device_runtime.10.sm_90.cubin
Extracting ELF file   11: cuda_device_runtime.11.sm_100.cubin
Extracting ELF file   12: cuda_device_runtime.12.sm_101.cubin
Extracting ELF file   13: cuda_device_runtime.13.sm_103.cubin
Extracting ELF file   14: cuda_device_runtime.14.sm_120.cubin
Extracting ELF file   15: cuda_device_runtime.15.sm_121.cubin
+ cuobjdump -xptx all cuda_device_runtime.o
Extracting PTX file and ptxas options    1: cuda_device_runtime.1.sm_121.ptx -arch=sm_121 --compile-only  -maxrregcount=32 
+ stat -c '%s %n' -- cuda_device_runtime.10.sm_90.cubin cuda_device_runtime.11.sm_100.cubin cuda_device_runtime.12.sm_101.cubin cuda_device_runtime.13.sm_103.cubin cuda_device_runtime.14.sm_120.cubin cuda_device_runtime.15.sm_121.cubin cuda_device_runtime.1.sm_121.ptx cuda_device_runtime.1.sm_50.cubin cuda_device_runtime.2.sm_52.cubin cuda_device_runtime.3.sm_60.cubin cuda_device_runtime.4.sm_61.cubin cuda_device_runtime.5.sm_70.cubin cuda_device_runtime.6.sm_75.cubin cuda_device_runtime.7.sm_80.cubin cuda_device_runtime.8.sm_86.cubin cuda_device_runtime.9.sm_89.cubin cuda_device_runtime.o
815232 cuda_device_runtime.10.sm_90.cubin
1325112 cuda_device_runtime.11.sm_100.cubin
1326872 cuda_device_runtime.12.sm_101.cubin
1325128 cuda_device_runtime.13.sm_103.cubin
1341240 cuda_device_runtime.14.sm_120.cubin
1341240 cuda_device_runtime.15.sm_121.cubin
789870 cuda_device_runtime.1.sm_121.ptx
532096 cuda_device_runtime.1.sm_50.cubin
532096 cuda_device_runtime.2.sm_52.cubin
532352 cuda_device_runtime.3.sm_60.cubin
532352 cuda_device_runtime.4.sm_61.cubin
746752 cuda_device_runtime.5.sm_70.cubin
736128 cuda_device_runtime.6.sm_75.cubin
748800 cuda_device_runtime.7.sm_80.cubin
748544 cuda_device_runtime.8.sm_86.cubin
748032 cuda_device_runtime.9.sm_89.cubin
3169184 cuda_device_runtime.o
+ python3 hack.py cuda_device_runtime.o
Entry 1 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 162896})
Entry 2 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 162896})
Entry 3 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 160712})
Entry 4 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 160712})
Entry 5 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 157816})
Entry 6 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 158448})
Entry 7 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 159352})
Entry 8 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 159440})
Entry 9 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 159416})
Entry 10 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 64, 'DataSize': 169664})
Entry 11 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 96, 'DataSize': 260456})
Entry 12 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 96, 'DataSize': 260080})
Entry 13 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 96, 'DataSize': 260456})
Entry 14 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 96, 'DataSize': 283024})
Entry 15 Container({'EntryKind': 1, 'Reserved': 257, 'EntrySize': 112, 'DataSize': 162968})
Entry 16 Container({'EntryKind': 2, 'Reserved': 257, 'EntrySize': 96, 'DataSize': 283024})
cuda_device_runtime.o has fat-binary
+ xxd entry.1
+ head
00000000: 0200 0101 4000 0000 507c 0200 0000 0000  ....@...P|......
00000010: 4d7c 0200 0000 0000 0700 0100 3200 0000  M|..........2...
00000020: 0000 0000 0000 0000 1120 0000 0000 0000  ......... ......
00000030: 0000 0000 0000 0000 801e 0800 0000 0000  ................
+ xxd data.1
+ head
00000000: a27f 454c 4602 0101 3307 0001 0053 0100  ..ELF...3....S..
00000010: be00 810c 0009 0200 12b2 2200 f50d 3205  .........."...2.
00000020: 3200 4000 3800 0000 4000 b201 0100 002e  2.@.8...@.......
00000030: 7368 7374 7274 6162 002e 0800 2779 6d08  shstrtab....'ym.
00000040: 00f0 295f 7368 6e64 7800 2e6e 762e 696e  ..)_shndx..nv.in
00000050: 666f 002e 7465 7874 2e5f 5a32 3463 6e70  fo..text._Z24cnp
00000060: 7274 436e 7076 3254 7261 6e73 6c61 7465  rtCnpv2Translate
00000070: 4572 726f 7231 3343 4e50 650a 0051 5f65  Error13CNPe..Q_e
00000080: 6e75 6d3b 00b5 676c 6f62 616c 2e69 6e69  num;..global.ini
00000090: 744b 000f 4500 1b3f 7265 6c7b 0020 0e32  tK..E..?rel{. .2
+ xxd entry.15
+ head
00000000: 0100 0101 7000 0000 987c 0200 0000 0000  ....p....|......
00000010: 987c 0200 4000 0000 0800 0800 7900 0000  .|..@.......y...
00000020: 0000 0000 0000 0000 1120 0000 0000 0000  ......... ......
00000030: 0000 0000 0000 0000 6f0d 0c00 0000 0000  ........o.......
00000040: 4800 0000 2100 0000 2d2d 636f 6d70 696c  H...!...--compil
00000050: 652d 6f6e 6c79 2020 2d6d 6178 7272 6567  e-only  -maxrreg
00000060: 636f 756e 743d 3332 2000 0000 0000 0000  count=32 .......
+ xxd data.15
+ head
00000000: 3c0a 2f2f 0300 f376 0a2e 7665 7273 696f  <.//...v..versio
00000010: 6e20 382e 380a 2e74 6172 6765 7420 736d  n 8.8..target sm
00000020: 5f31 3231 0a2e 6164 6472 6573 735f 7369  _121..address_si
00000030: 7a65 2036 340a 0a2e 656e 7472 7920 5f5f  ze 64...entry __
00000040: 6e76 5f73 7461 7469 635f 3530 5f5f 3736  nv_static_50__76
00000050: 3264 6630 3331 5f32 325f 6375 6461 5f64  2df031_22_cuda_d
00000060: 6576 6963 655f 7275 6e74 696d 655f 6375  evice_runtime_cu
00000070: 5f61 6638 3933 3236 665f 3135 3430 385f  _af89326f_15408_
00000080: 5f5a 3136 6d65 6d73 6574 5f33 642f 0064  _Z16memset_3d/.d
00000090: 496a 4c69 3045 0400 5145 7631 324d 2200  IjLi0E..QEv12M".
```

Taking entry 1 as the example:
- `cuda_device_runtime.1.sm_50.cubin` has size of 532096 but the hack script
  shows the corresponding data size is 162896. That shows the entry data is at
  least compressed.
- The initial bytes from `data.1` shows, after the first byte 0xa2, it should
  be a ELF object. The first byte may be a tag indicating how to
  decompress/decode the entry data into a ELF object.
