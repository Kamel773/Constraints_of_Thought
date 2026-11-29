import cadquery as cq

# Step 1: Define dimensions
leg_width = 0.416667
horizontal_width = 0.083333
horizontal_height = horizontal_width  # Horizontal rectangle is square
leg_height = 0.7  # Arbitrary height for the legs, must be > horizontal_height
extrude_height = 0.475  # Thickness of the table (height of extrusion)
hole_diameter = 0.1375

# Compute total width
u_total_width = 2 * leg_width + horizontal_width
u_total_height = leg_height

# Step 2: Left leg rectangle (bottom left corner at (0,0))
left_leg = cq.Workplane("XY").rect(leg_width, leg_height, centered=False).translate((0, 0, 0)).extrude(extrude_height)

# Step 3: Right leg rectangle (bottom left at (leg_width+horizontal_width, 0))
right_leg = cq.Workplane("XY").rect(leg_width, leg_height, centered=False).translate((leg_width + horizontal_width, 0, 0)).extrude(extrude_height)

# Step 4: Horizontal section rectangle (bottom left at (leg_width, leg_height-horizontal_height))
horizontal = cq.Workplane("XY").rect(horizontal_width, horizontal_height, centered=False).translate((leg_width, leg_height - horizontal_height, 0)).extrude(extrude_height)

# Step 5: Combine all three solids into a single object
profile = left_leg.union(right_leg).union(horizontal)

# Step 6: Find center of the horizontal section's top face for hole placement
horizontal_center_x = leg_width + horizontal_width / 2
horizontal_center_y = leg_height - horizontal_height / 2

# Step 7: Cut the hole through the horizontal section from the top face
# Use the overall profile to perform the hole operation
# We select the top face for the hole
profile_with_hole = profile.faces('>Z').workplane().center(horizontal_center_x, horizontal_center_y).hole(hole_diameter)

# Step 8: Export the resulting solid as STL
profile_with_hole.val().exportStl("Const.stl")