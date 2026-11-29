import cadquery as cq

# Parameters
total_width = 0.75  # Rectangle width
rect_height = 0.5   # Rectangle height
rect_depth = 0.25   # Extrusion depth
cutout_size = 0.25  # Square cutout size

# Create the base rectangle and extrude to get a 3D solid
base = cq.Workplane('XY').rect(total_width, rect_height).extrude(rect_depth)

# Calculate the position of the square cutout (on top face)
cutout_center_x = 0
# The top edge of the square aligns with the center of the rectangle's top edge (Y = rect_height/2)
# So the square extends downward, so its center is at:
# Y = rect_height/2 - cutout_size/2
cutout_center_y = (rect_height / 2) - (cutout_size / 2)

# Cut the square from the solid
result = (
    base
    .faces('>Z')
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-rect_depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
