import cadquery as cq

# Parameters
diameter_outer = 1.5
height = 0.381001
diameter_hole = 0.060198

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter_outer / 2)
    .extrude(height)
)

# Cut the vertical hole through the center
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(diameter_hole / 2)
    .extrude(-height)
)

# Export as STL
result.val().exportStl("ToT.stl")