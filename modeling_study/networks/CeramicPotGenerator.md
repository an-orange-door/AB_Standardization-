# CeramicPotGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/SetDressing/AB.CeramicPotGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/CeramicPotGenerator_1.0/AB_8_8Sop_1CeramicPotGenerator_8_81.0`
- operator: `AB::CeramicPotGenerator::1.0` label "AB Ceramic Pots"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 71
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`groupcreate` 12, `blast` 8, `merge` 5, `null` 5, `revolve` 4, `convert` 4, `uvflatten::2.0` 4, `uvlayout::2.0` 4, `normal` 4, `groupdelete` 4, `reverse` 4, `edit` 3, `xform` 3, `uvtransform::2.0` 3, `curve` 1, `name` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (70 nodes, context Sop)


#### `/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,0,0 -0.2286,0,0 -0.254,0,0 -0.2794,0,0 -0.2794,0.0254,0 -0.2794,0.0254,0 -0.3048,0.0254,0 -0.3302,0.0508,0 -0.381,0.2032,0 -0.3556,0.4064,0 -0.127,0.5588,0 -0.1016,0.5842,0 -0.1016,0.6096,0 -0.1016,0.635,0 -0.1016,0.6604,0 -0.1016,0.6858,0 -0.0762,0.6858,0 -0.0508,0.6858,0 -0.0254,0.6858,0 -0.0254,0.6604,0 -0.0254,0.635,0 -0.0254,0.6096,0 0,0.6096,0 " · `close` = "off"

#### `/revolve1` — `revolve`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 2 · `orderu` = 4

#### `/group1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-80-81-82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103 p1564-1565-1566-1567-1568-1569-1570-1571-1572-1573-1574-1575-1576-1577-1578-1579-1580-1581-1582-1583-1584-1585-1586-1587-1588-1589-1590-1591-1592-1593-1594-1595-1596-1597-1598-1599-1560-1561-1562-1563-1564 p736-696 p1616-1576-1536-1496-1456-1416-1376-1336-1296-1256-1216-1176-1136-1096-1056-1016-976-936-896-856-816-776-736 p696-656-616-576-536-496-456-416-376-336-296-256-216-176-136-96-56-16 p1636-1596-1556-1516-1476-1436-1396-1356-1316-1276-1236-1196-1156-1116-1076-1036-996-956-916-876-836-796-756-716-676-636-596-556-516-476-436-396-356-316-276-236-196-156-116-76-36 p1626-1586-1546-1506-1466-1426-1386-1346-1306-1266-1226-1186-1146-1106-1066-1026-986-946-906-866-826-786-746-706-666-626-586-546-506-466-426-386-346-306-266-226-186-146-106-66-26" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/uvflatten1` — `uvflatten::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=4)]: `group` = "" · `uvattrib` = uv · `method` = "scp" · `existinguvs` = 0 · `keepexistingseams` = "off" · `keepexistinglayout` = "off" · `pinboundaries` = "off" · `flattening` = 0 · `seamgroup` = group1 · `sepparm3` =  · `vertexpins` = 0 · `usepins` = "on" · `pins` = 3 · `alignedvertices` = 0 · `usealignments` = "on" · `alignments` = 0 · `straighedloops` = 0 · `usestraightenings` = "on" · `straightenings` = 0 · `layout` = 0 · `manuallayout` = "on" · `layoutseamgroup` = group1 · `sepparm4` =  · `lvertexpins` = 1 · `lpins` = 3 · `lalignedvertices` = 1 · `lalignments` = 0 · `lstraightenedloops` = 0 · `lstraightenings` = 0 · `outputgroups` = 0 · `useoutputseams` = "off" · `outputseams` = outputseams · `useoutputconstrislands` = "off" · `outputconstrislands` = constrainedprims · `layoutbox` = 0 · `bboxcenter` = 0.50209001984330826 0.5 · `bboxsize` = 1.0055576903396286 1 · `usepin0` = "on" · `primvert0` = 86 0 · `pinuv0` = 0.99389749765396118 0.0033853128552436829 · `pinrefuv0` = 0.96364384889602661 0.0021382942795753479 · `usepin1` = "on" · `primvert1` = 86 1 · `pinuv1` = 0.96364384889602661 0.0021382942795753479 · `pinrefuv1` = 0.96273905038833618 0.012651048600673676 · `usepin2` = "on" · `primvert2` = 87 1 · `pinuv2` = 0.93391686677932739 -0.0014461055397987366 · `pinrefuv2` = 0.93233644962310791 0.0087755694985389709 · `lprimvert0` = 86 0 · `lpinuv0` = 0.99389749765396118 0.0033853128552436829 · `lpinrefuv0` = 0.96364384889602661 0.0021382942795753479 · `lprimvert1` = 86 1 · `lpinuv1` = 0.96364384889602661 0.0021382942795753479 · `lpinrefuv1` = 0.96273905038833618 0.012651048600673676 · `lprimvert2` = 87 1 · `lpinuv2` = 0.93391686677932739 -0.0014461055397987366 · `lpinrefuv2` = 0.93233644962310791 0.0087755694985389709

#### `/uvlayout3` — `uvlayout::2.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1.0000000000000001e-05 · `scaletolerance` = 0.0050000000000000001

#### `/edit2` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/revolve2` — `revolve`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/edit4` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/convert2` — `convert`
- inputs: 0 ← `revolve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 2 · `orderu` = 4

#### `/group2` — `groupcreate`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-80-81-82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103 p1564-1565-1566-1567-1568-1569-1570-1571-1572-1573-1574-1575-1576-1577-1578-1579-1580-1581-1582-1583-1584-1585-1586-1587-1588-1589-1590-1591-1592-1593-1594-1595-1596-1597-1598-1599-1560-1561-1562-1563-1564 p736-696 p1616-1576-1536-1496-1456-1416-1376-1336-1296-1256-1216-1176-1136-1096-1056-1016-976-936-896-856-816-776-736 p696-656-616-576-536-496-456-416-376-336-296-256-216-176-136-96-56-16 p1636-1596-1556-1516-1476-1436-1396-1356-1316-1276-1236-1196-1156-1116-1076-1036-996-956-916-876-836-796-756-716-676-636-596-556-516-476-436-396-356-316-276-236-196-156-116-76-36 p1626-1586-1546-1506-1466-1426-1386-1346-1306-1266-1226-1186-1146-1106-1066-1026-986-946-906-866-826-786-746-706-666-626-586-546-506-466-426-386-346-306-266-226-186-146-106-66-26" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/uvflatten2` — `uvflatten::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=4)]: `group` = "" · `uvattrib` = uv · `method` = "scp" · `existinguvs` = 0 · `keepexistingseams` = "off" · `keepexistinglayout` = "off" · `pinboundaries` = "off" · `flattening` = 0 · `seamgroup` = group2 · `sepparm3` =  · `vertexpins` = 0 · `usepins` = "on" · `pins` = 3 · `alignedvertices` = 0 · `usealignments` = "on" · `alignments` = 0 · `straighedloops` = 0 · `usestraightenings` = "on" · `straightenings` = 0 · `layout` = 0 · `manuallayout` = "on" · `layoutseamgroup` = group2 · `sepparm4` =  · `lvertexpins` = 1 · `lpins` = 0 · `lalignedvertices` = 1 · `lalignments` = 0 · `lstraightenedloops` = 0 · `lstraightenings` = 0 · `outputgroups` = 0 · `useoutputseams` = "off" · `outputseams` = outputseams · `useoutputconstrislands` = "off" · `outputconstrislands` = constrainedprims · `layoutbox` = 0 · `bboxcenter` = 0.50209001984330826 0.5 · `bboxsize` = 1.0055576903396286 1 · `usepin0` = "on" · `primvert0` = 86 0 · `pinuv0` = 0.99389749765396118 0.0033853128552436829 · `pinrefuv0` = 0.96364384889602661 0.0021382942795753479 · `usepin1` = "on" · `primvert1` = 86 1 · `pinuv1` = 0.96364384889602661 0.0021382942795753479 · `pinrefuv1` = 0.96273905038833618 0.012651048600673676 · `usepin2` = "on" · `primvert2` = 87 1 · `pinuv2` = 0.93391686677932739 -0.0014461055397987366 · `pinrefuv2` = 0.93233644962310791 0.0087755694985389709

#### `/uvlayout4` — `uvlayout::2.0`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1.0000000000000001e-05 · `scaletolerance` = 0.0050000000000000001

#### `/revolve3` — `revolve`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/convert3` — `convert`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 2 · `orderu` = 4

#### `/group3` — `groupcreate`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-80-81-82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103 p1564-1565-1566-1567-1568-1569-1570-1571-1572-1573-1574-1575-1576-1577-1578-1579-1580-1581-1582-1583-1584-1585-1586-1587-1588-1589-1590-1591-1592-1593-1594-1595-1596-1597-1598-1599-1560-1561-1562-1563-1564 p736-696 p1616-1576-1536-1496-1456-1416-1376-1336-1296-1256-1216-1176-1136-1096-1056-1016-976-936-896-856-816-776-736 p696-656-616-576-536-496-456-416-376-336-296-256-216-176-136-96-56-16 p1636-1596-1556-1516-1476-1436-1396-1356-1316-1276-1236-1196-1156-1116-1076-1036-996-956-916-876-836-796-756-716-676-636-596-556-516-476-436-396-356-316-276-236-196-156-116-76-36 p1626-1586-1546-1506-1466-1426-1386-1346-1306-1266-1226-1186-1146-1106-1066-1026-986-946-906-866-826-786-746-706-666-626-586-546-506-466-426-386-346-306-266-226-186-146-106-66-26" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/uvflatten3` — `uvflatten::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=4)]: `group` = "" · `uvattrib` = uv · `method` = "scp" · `existinguvs` = 0 · `keepexistingseams` = "off" · `keepexistinglayout` = "off" · `pinboundaries` = "off" · `flattening` = 0 · `seamgroup` = group3 · `sepparm3` =  · `vertexpins` = 0 · `usepins` = "on" · `pins` = 3 · `alignedvertices` = 0 · `usealignments` = "on" · `alignments` = 0 · `straighedloops` = 0 · `usestraightenings` = "on" · `straightenings` = 0 · `layout` = 0 · `manuallayout` = "on" · `layoutseamgroup` = group3 · `sepparm4` =  · `lvertexpins` = 1 · `lpins` = 0 · `lalignedvertices` = 1 · `lalignments` = 0 · `lstraightenedloops` = 0 · `lstraightenings` = 0 · `outputgroups` = 0 · `useoutputseams` = "off" · `outputseams` = outputseams · `useoutputconstrislands` = "off" · `outputconstrislands` = constrainedprims · `layoutbox` = 0 · `bboxcenter` = 0.50209001984330826 0.5 · `bboxsize` = 1.0055576903396286 1 · `usepin0` = "on" · `primvert0` = 86 0 · `pinuv0` = 0.99389749765396118 0.0033853128552436829 · `pinrefuv0` = 0.96364384889602661 0.0021382942795753479 · `usepin1` = "on" · `primvert1` = 86 1 · `pinuv1` = 0.96364384889602661 0.0021382942795753479 · `pinrefuv1` = 0.96273905038833618 0.012651048600673676 · `usepin2` = "on" · `primvert2` = 87 1 · `pinuv2` = 0.93391686677932739 -0.0014461055397987366 · `pinrefuv2` = 0.93233644962310791 0.0087755694985389709

#### `/uvlayout5` — `uvlayout::2.0`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1.0000000000000001e-05 · `scaletolerance` = 0.0050000000000000001

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/blast4` — `blast`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1024)]: `group` = 2000-2399 · `negate` = "on"

#### `/inside_vs_2` — `groupcreate`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/blast3` — `blast`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1024)]: `group` = 2000-2399 · `negate` = "off"

#### `/outside_vs_2` — `groupcreate`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge3` — `merge`
- inputs: 0 ← `inside_vs_2`; 1 ← `outside_vs_2`

#### `/transform1` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = -1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/blast2` — `blast`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=1024)]: `group` = 1680-2399 · `negate` = "on"

#### `/inside_vs_1` — `groupcreate`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/blast1` — `blast`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=1024)]: `group` = 1680-2399 · `negate` = "off"

#### `/outside_vs_1` — `groupcreate`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge2` — `merge`
- inputs: 0 ← `inside_vs_1`; 1 ← `outside_vs_1`

#### `/reverse2` — `reverse`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal1` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = group*

#### `/VS_OUT_01` — `null`
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/reverse3` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal2` — `normal`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1061)]: `group1` = group*

#### `/VS_OUT_02` — `null`
- inputs: 0 ← `groupdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout5`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/blast5` — `blast`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1024)]: `group` = "1677 2040-2399" · `negate` = "off"

#### `/outside_vs_3` — `groupcreate`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/blast6` — `blast`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1024)]: `group` = "1677 2040-2399" · `negate` = "on"

#### `/inside_vs_3` — `groupcreate`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge4` — `merge`
- inputs: 0 ← `outside_vs_3`; 1 ← `inside_vs_3`

#### `/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = -1 0 1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/reverse4` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal3` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/groupdelete4` — `groupdelete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1061)]: `group1` = group*

#### `/VS_OUT_03` — `null`
- inputs: 0 ← `groupdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/edit5` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/revolve4` — `revolve`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/convert4` — `convert`
- inputs: 0 ← `revolve4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 2 · `orderu` = 4

#### `/group4` — `groupcreate`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-80-81-82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103 p1564-1565-1566-1567-1568-1569-1570-1571-1572-1573-1574-1575-1576-1577-1578-1579-1580-1581-1582-1583-1584-1585-1586-1587-1588-1589-1590-1591-1592-1593-1594-1595-1596-1597-1598-1599-1560-1561-1562-1563-1564 p736-696 p1616-1576-1536-1496-1456-1416-1376-1336-1296-1256-1216-1176-1136-1096-1056-1016-976-936-896-856-816-776-736 p696-656-616-576-536-496-456-416-376-336-296-256-216-176-136-96-56-16 p1636-1596-1556-1516-1476-1436-1396-1356-1316-1276-1236-1196-1156-1116-1076-1036-996-956-916-876-836-796-756-716-676-636-596-556-516-476-436-396-356-316-276-236-196-156-116-76-36 p1626-1586-1546-1506-1466-1426-1386-1346-1306-1266-1226-1186-1146-1106-1066-1026-986-946-906-866-826-786-746-706-666-626-586-546-506-466-426-386-346-306-266-226-186-146-106-66-26" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/uvflatten4` — `uvflatten::2.0`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=4)]: `group` = "" · `uvattrib` = uv · `method` = "scp" · `existinguvs` = 0 · `keepexistingseams` = "off" · `keepexistinglayout` = "off" · `pinboundaries` = "off" · `flattening` = 0 · `seamgroup` = group4 · `sepparm3` =  · `vertexpins` = 0 · `usepins` = "on" · `pins` = 3 · `alignedvertices` = 0 · `usealignments` = "on" · `alignments` = 0 · `straighedloops` = 0 · `usestraightenings` = "on" · `straightenings` = 0 · `layout` = 0 · `manuallayout` = "on" · `layoutseamgroup` = group4 · `sepparm4` =  · `lvertexpins` = 1 · `lpins` = 0 · `lalignedvertices` = 1 · `lalignments` = 0 · `lstraightenedloops` = 0 · `lstraightenings` = 0 · `outputgroups` = 0 · `useoutputseams` = "off" · `outputseams` = outputseams · `useoutputconstrislands` = "off" · `outputconstrislands` = constrainedprims · `layoutbox` = 0 · `bboxcenter` = 0.50209001984330826 0.5 · `bboxsize` = 1.0055576903396286 1 · `usepin0` = "on" · `primvert0` = 86 0 · `pinuv0` = 0.99389749765396118 0.0033853128552436829 · `pinrefuv0` = 0.96364384889602661 0.0021382942795753479 · `usepin1` = "on" · `primvert1` = 86 1 · `pinuv1` = 0.96364384889602661 0.0021382942795753479 · `pinrefuv1` = 0.96273905038833618 0.012651048600673676 · `usepin2` = "on" · `primvert2` = 87 1 · `pinuv2` = 0.93391686677932739 -0.0014461055397987366 · `pinrefuv2` = 0.93233644962310791 0.0087755694985389709

#### `/uvlayout6` — `uvlayout::2.0`
- inputs: 0 ← `uvflatten4`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1.0000000000000001e-05 · `scaletolerance` = 0.0050000000000000001

#### `/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout6`
- parms [defaults: consensus(n=301)]: `t` = 1 1 0 · `s` = 1 1 1

#### `/blast7` — `blast`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=1024)]: `group` = "0-39 2000-2399" · `negate` = "off"

#### `/outside_vs_4` — `groupcreate`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/blast8` — `blast`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=1024)]: `group` = "0-39 2000-2399" · `negate` = "on"

#### `/inside_vs_4` — `groupcreate`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge5` — `merge`
- inputs: 0 ← `outside_vs_4`; 1 ← `inside_vs_4`

#### `/transform3` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/reverse1` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal4` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/groupdelete5` — `groupdelete`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1061)]: `group1` = group*

#### `/VS_OUT_04` — `null`
- inputs: 0 ← `groupdelete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `VS_OUT_01`; 1 ← `VS_OUT_02`; 2 ← `VS_OUT_03`; 3 ← `VS_OUT_04`

#### `/name1` — `name`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = inside_vs_1 · `name1` = inside_vs_1

#### `/CERAMICS` — `null` [display, render]
- inputs: 0 ← `name1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `CERAMICS`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
