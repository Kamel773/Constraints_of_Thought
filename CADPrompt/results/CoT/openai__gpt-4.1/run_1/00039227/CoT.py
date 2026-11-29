import cadquery as cq

# Parameters
diameter = 1.27949
rect_length = 0.787604
rect_width = 0.506095
height = 1  # Set cylinder height to 1 unit (adjust as needed)

# Create the cylinder
cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(height)

# Create the rectangle cutout
rect_cut = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(height + 2)  # Ensure it fully cuts through the cylinder
    .translate((0, 0, -1))  # Position to cut through entire cylinder
)

# Cut the rectangle from the cylinder
result = cylinder.cut(rect_cut)

# Export the result as STL
result.val().exportStl("CoT.stl")