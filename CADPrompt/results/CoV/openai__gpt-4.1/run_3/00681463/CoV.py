import cadquery as cq
# Create a box with specified dimensions
result = cq.Workplane('XY').box(1.5, 0.720946, 0.004152)
# Select only edges that are long enough to fillet, avoiding errors
# The fillet radius must be less than half the thickness of the smallest box dimension
# Since 0.004152 is the smallest, use a smaller radius. Let's use 0.0015
result = result.edges('|X').fillet(0.0015)
# Export STL
result.val().exportStl('CoV.stl')