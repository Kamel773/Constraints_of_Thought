import cadquery as cq

# Parameters
diameter_cylinder = 0.988192
height_cylinder = 0.75
diameter_octagon = 0.79436
sides_octagon = 8

# Create main cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_cylinder/2)
    .extrude(height_cylinder)
)

# Create octagon profile for hole (inscribed in given diameter)
octagon = (
    cq.Workplane("XY")
    .polygon(sides_octagon, diameter_octagon)
)

# Cut the octagonal hole
result = (
    cylinder
    .faces("<Z")
    .workplane()
    .center(0,0)
    .polygon(sides_octagon, diameter_octagon)
    .cutBlind(-height_cylinder)
)

# Export as STL
result.val().exportStl("ToT.stl")