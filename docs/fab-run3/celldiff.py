#!/usr/bin/env python3
"""Cell-level GDS diff: per-cell hash of shapes and instances; prints removed, added and changed cells.
Used 2026-12 to confirm rf v12 / wired v13 differ from our v11 only in one cell each (CHIPS-IN-FAB.md).
Usage (KLayout python, e.g. the 490e0fc7 image): python3 celldiff.py old.gds new.gds"""
import klayout.db as db, sys, hashlib
def sig(path):
    ly=db.Layout(); ly.read(path); out={}
    for c in ly.each_cell():
        h=hashlib.sha1()
        for li in ly.layer_indexes():
            info=ly.get_info(li); shp=sorted(str(s) for s in c.shapes(li).each())
            if shp: h.update(f"{info}:{len(shp)}".encode()); [h.update(x.encode()) for x in shp]
        insts=sorted(f"{ly.cell(i.cell_index).name}@{i.trans}*{i.na}x{i.nb}" for i in c.each_inst())
        for x in insts: h.update(x.encode())
        out[c.name]=h.hexdigest()
    return out
a=sig(sys.argv[1]); b=sig(sys.argv[2])
only_a=sorted(set(a)-set(b)); only_b=sorted(set(b)-set(a)); ch=sorted(k for k in set(a)&set(b) if a[k]!=b[k])
print("cells",len(a),len(b)); print("removed",len(only_a),only_a[:30]); print("added",len(only_b),only_b[:40]); print("changed",len(ch),ch[:60])
