import sys, zlib
data = open(sys.argv[1],'rb').read()
print("file bytes", len(data), "plain markers:", [m for m in (b'SECRET_VEX_MARKER',b'SECRET_PY_MARKER',b'SECRET_PYSOP_MARKER',b'black') if m in data])
# find gzip streams and decompress
i=0; found=0
while True:
    i = data.find(b'\x1f\x8b\x08', i)
    if i<0: break
    try:
        d = zlib.decompressobj(31).decompress(data[i:])
        found+=1
        print(" gzip stream at", i, "len", len(d), "markers:", [m for m in (b'SECRET_VEX_MARKER',b'12.345',b'SECRET_PYSOP_MARKER',b'LICENSEGATE') if m in d])
    except Exception as e:
        pass
    i+=3
print("gzip streams", found)
