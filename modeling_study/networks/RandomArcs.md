# RandomArcs 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.RandomArcs.1.0.hda`
- extracted: `C:/abtmp/mx/RandomArcs_1.0/AB_8_8Sop_1RandomArcs_8_81.0`
- operator: `AB::RandomArcs::1.0` label "AB Random Arcs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `rings_start` "Rings Start" float · default `0.193` · range `0 1`
- `rings_end` "Rings End" float · default `0.165` · range `0 1`
- `num_rings` "Num Rings" integer · default `4` · range `0 10`
- `ring_seed` "Ring Seed" integer · default `2` · range `0 10`
- `randomness` "Randomness" float · default `0.353` · range `0 1`

## Node type census

`attribwrangle` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `null1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "detail" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `rings_start` = ƒ`ch("../rings_start")` · `rings_end` = ƒ`ch("../rings_end")` · `num_rings` = ƒ`ch("../num_rings")` · `ring_seed` = ƒ`ch("../ring_seed")` · `randomness` = ƒ`ch("../randomness")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `rings_start`, `rings_end`, `num_rings`, `ring_seed`, `randomness`, `vex_precision`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
#define TAU 6.283185307179586
#define PI 3.1415926533589793

int segment (float rad_min;
                        float rad_max;
                        float start_theta;
                        float end_theta;        
                        int resolution;) {

        float theta;
        int pt;
        int prim = addprim(geoself(), "poly");
        float theta_step = (end_theta - start_theta) / (float)resolution;

        // inner radius
        for (int step = 0; step < resolution+1; step++) {
            theta = start_theta + (theta_step * step);
                pt = addpoint(geoself(), set(cos(theta)*rad_min,sin(theta)*rad_min,0));
                addvertex(geoself(), prim, pt); 
        }
        // Outer Radius
        for (int step = 0; step < resolution+1; step++) {
            theta = end_theta - (theta_step * step);
                pt = addpoint(geoself(), set(cos(theta)*rad_max,sin(theta)*rad_max,0)); 
                addvertex(geoself(), prim, pt);
        }
  
        return prim;

}

int ring(float  min_arc;
                float   max_arc;
                float   radius_min;
                float   radius_max;
                float   skip_chance;
                int     ring_id;
                float   ring_seed;){
        
        float theta = 0;
        float rand_step;
        int seg_num = ring_id;

        //Ring Logic
        while (1) {  
                float  rand_step = fit(rand(seg_num*ring_seed), 0, 1, min_arc, max_arc);
    
            if(rand(seg_num+9381+ring_seed ) > skip_chance) {
            segment(radius_min, radius_max, theta, theta+rand_step, 12);
                }

                theta += rand_step;
            seg_num += 1;

            if (theta >= TAU)
        break;
         }

         return 1;
}

//Entire System 
int     num_rings = chi("num_rings");
float   rings_start =chf("rings_start"); 
float   rings_end = chf("rings_end");
float   rings_step = (rings_end - rings_start / (float)num_rings); 
float   rings_radius =  rings_start;
float   seed = chi("ring_seed");
float   randomness = chf("randomness");
 
 for (int i = 0; i < num_rings; i++){
     ring(0.01, .1,  rings_radius, rings_radius*1.1, randomness, i, seed);  
     rings_radius += rings_step;
 }
```
