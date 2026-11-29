import cadquery as cq

# Create the base cylinder
base_diameter = 0.567213
base_height = 0.5625
small_diameter = 0.266022
small_height = 0.1875

result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
    .faces("+Z")
    .workplane()
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
