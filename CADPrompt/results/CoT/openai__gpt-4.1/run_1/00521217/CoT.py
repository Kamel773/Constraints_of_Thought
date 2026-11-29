import cadquery as cq

# Dimensions
main_diameter = 0.059646
main_height = 0.750036
small_diameter = main_diameter / 2  # 0.029823
small_height = main_height * 5     # 3.75018

# Create the large cylinder
main_cylinder = cq.Workplane('XY').circle(main_diameter/2).extrude(main_height)

# Create the smaller, longer cylinder on the bottom of the first
small_cylinder = (
    cq.Workplane('XY')
    .circle(small_diameter/2)
    .extrude(small_height)
    .translate((0, 0, -small_height))  # Move so its top touches the bottom of main_cylinder
)

# Combine both cylinders
result = main_cylinder.union(small_cylinder)

# Export to STL
result.val().exportStl("CoT.stl")
