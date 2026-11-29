import cadquery as cq

# Define triangle vertices in the ZX plane (Y=0)
base = 0.75
height = 0.75
thickness = 0.03

# Points of right triangle in ZX:
# (0,0,0), (base,0,0), (0,0,height)
vertices = [
    (0, 0, 0),
    (base, 0, 0),
    (0, 0, height)
]

# Create a workplane in the ZX plane at Y=0
# In cadquery, the 'normal' argument is not valid for Workplane; use 'plane' instead.
# The ZX plane can be used via plane='ZX':
tri = (
    cq.Workplane("ZX", origin=(0, 0, 0))
    .polyline(vertices)
    .close()
    .extrude(thickness)
)

# Center along Y axis: move by -thickness/2 in Y
tri = tri.translate((0, -thickness/2, 0))

tri.val().exportStl("CoT.stl")
