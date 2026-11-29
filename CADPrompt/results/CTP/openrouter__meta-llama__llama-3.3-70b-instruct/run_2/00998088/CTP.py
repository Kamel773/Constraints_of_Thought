import cadquery as cq

dim_x = 1.5
dim_y = 0.413793
dim_z = 0.031034
radius = 0.025
dim_cut_x = (dim_x - 1.28276) / 2
dim_cut_y = dim_y - 0.31034

result = (
    cq.Workplane('XY')
    .rect(dim_x, dim_y)
    .extrude(dim_z)
    .faces('>Z')
    .fillet(radius)
    .workplane()
    .rect(dim_cut_x, dim_cut_y)
    .cutThruAll()
    .faces('>Z')
    .fillet(radius)
)
result.val().exportStl('CTP.stl')