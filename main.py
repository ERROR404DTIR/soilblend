#!/usr/bin/env python3
"""Scale a growing-medium ratio to a target volume."""
import argparse,json

def calculate(volume,base,aeration,organic):
    if volume<=0 or min(base,aeration,organic)<0 or base+aeration+organic<=0: raise ValueError("Volume must be positive and ratio parts non-negative with a positive sum.")
    total=base+aeration+organic
    return {"base_l":volume*base/total,"aeration_l":volume*aeration/total,"organic_l":volume*organic/total,"total_l":volume}

def main():
    p=argparse.ArgumentParser(description="Growing-medium recipe scaler")
    for k,v in [("volume",60),("base",3),("aeration",1),("organic",1)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert abs(sum(calculate(60,3,1,1)[k] for k in ("base_l","aeration_l","organic_l"))-60)<1e-9; print("Self-test passed."); return
        print(json.dumps(calculate(a.volume,a.base,a.aeration,a.organic),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
