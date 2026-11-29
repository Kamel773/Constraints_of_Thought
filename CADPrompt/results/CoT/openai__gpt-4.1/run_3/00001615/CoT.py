import cadquery as cq

# Parameters
diameter = 0.6
height = 1.5
cut_length = 0.235  # approx 1/4th diameter
cut_width = diameter
cut_height = 0.292  # approx 1/5th height

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(height)

# Position the rectangle to cut: 
# - Centered on X (since width == cylinder diameter)
# - Y is offset so that the rectangular cut is centered along Y
# - Z is at the very top, then extruded downwards (negative Z)
cut = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(cut_width, cut_length)
    .extrude(-cut_height)
    .translate((0, 0, height))  # move to the top of the cylinder
)

# Cut out the rectangular portion
result = cylinder.cut(cut)

# Export the result as STL
result.val().exportStl("CoT.stl")