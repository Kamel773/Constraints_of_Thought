import cadquery as cq
len_ = 1.5
wid = 0.52105
hgt = 0.15789
offset = 0.067116
d = (len_ / 2) + 2 * offset
r = d / 2

# cadquery.Workplane.box does not have a 'center' keyword. To center the box, use .center(0, 0, 0) then box, or rely on default behavior (box is centered in XY, extends in +Z by default)
# To center in Z, we use .center(0, 0, 0).box(len_, wid, hgt, combine=True)
# But box by default is centered on XY and extrudes +Z, not centered in Z. We can use .center(0, 0).box(len_, wid, hgt).translate((0, 0, -hgt/2)) or use .box(..., combine=True) if desired. But most likely, simply removing 'center=True' is enough in the latest CadQuery.

result = (
    cq.Workplane('XY')
    .box(len_, wid, hgt)
    .cut(
        cq.Workplane('YZ')
        .center(-len_/2, 0)
        .moveTo(0, 0)
        .radiusArc((r, 0), r)
        .lineTo(-r, 0)
        .close()
        .extrude(wid, both=True)
    )
)

result.val().exportStl('CTP.stl')