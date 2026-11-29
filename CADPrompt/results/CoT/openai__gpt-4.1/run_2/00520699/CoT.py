import cadquery as cq

# Parameters
diam_circle = 0.15  # diameter of the circle
height_cyl = 0.0375  # height of cylinder
rect_length = 0.691425  # length of rectangle
rect_width = 0.093715  # width of rectangle
rect_height = 0.02625  # height of rectangle (slightly less than cylinder)

# Step 1: Create the base (bulb) - a small cylinder
bulb = (
    cq.Workplane('XY')
    .circle(diam_circle / 2)
    .extrude(height_cyl)
)

# Step 2: Add the long rectangle (stem) at the top edge of the bulb
# The rectangle should extend from the circle and sit flush on top
# Position rectangle so that one of its short sides is tangent to the circle
# Calculate offset: circle radius + half rectangle length
circle_radius = diam_circle / 2
rect_offset = circle_radius + (rect_length / 2)

stem = (
    cq.Workplane('XY')
    .workplane(offset=height_cyl - 0.5*rect_height)  # place the stem so its bottom is flush with the bulb top
    .center(rect_offset, 0)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 3: Combine the two parts
thermometer = bulb.union(stem)

# Step 4: Rotate the assembly for proper orientation (e.g., so stem is along Z)
thermometer = thermometer.rotate((0,0,0), (0,1,0), -90)  # rotate -90 deg around Y so stem is vertical

# Save to STL
thermometer.val().exportStl("CoT.stl")
