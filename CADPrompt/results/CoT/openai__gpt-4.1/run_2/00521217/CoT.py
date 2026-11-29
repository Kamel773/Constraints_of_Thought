import cadquery as cq

# Dimensions
main_diameter = 0.059646
main_height = 0.750036
small_diameter = main_diameter / 2  # 0.029823
small_height = main_height * 5     # 3.75018

# Create the large cylinder
result = (
    cq.Workplane("XY")
    .circle(main_diameter / 2)
    .extrude(main_height)
)

# Create the smaller, longer cylinder on the bottom face
result = (
    result
    .faces("<Z")
    .workplane()
    .circle(small_diameter / 2)
    .extrude(-small_height)
)

# Export the result as STL
result.val().exportStl("CoT.stl")