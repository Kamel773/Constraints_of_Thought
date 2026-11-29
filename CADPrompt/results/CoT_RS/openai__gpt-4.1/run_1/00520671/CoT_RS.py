import cadquery as cq

# Parameters
d1 = 1.5        # Diameter of main cylinder
h1 = 0.06       # Height of main cylinder
d2 = 0.75       # Diameter of second cylinder
h2 = 0.375      # Height of second cylinder
rect_len = 0.21 # Rectangle length (x-direction)
rect_wid = 0.45 # Rectangle width (y-direction)
pad = 0.12      # Padding from edge of first cylinder

# Step 1: Main cylinder
main_cyl = cq.Workplane('XY').circle(d1 / 2).extrude(h1)

# Step 2: Second cylinder, centered
second_cyl = cq.Workplane('XY').circle(d2 / 2).extrude(h2)

# Step 3: Cut rectangle from first cylinder
# The rectangle will be positioned on the right side, padding from the outer edge.
# Find x-position for center of rectangle:
# Edge of main cylinder: d1/2
# Rectangle extends rect_len/2 to each side of its center, so center is at:
# x = (d1/2) - pad - (rect_len/2)
rect_center_x = (d1 / 2) - pad - (rect_len / 2)
rect_center_y = 0

# The rectangle should extend through the main cylinder in z.
cut_rect = (cq.Workplane('XY')
            .center(rect_center_x, rect_center_y)
            .rect(rect_len, rect_wid)
            .extrude(h1 + 0.01))  # a bit more than h1 to ensure cut through

# Step 4: Combine and cut
result = main_cyl.union(second_cyl).cut(cut_rect)

# Export
result.val().exportStl("CoT_RS.stl")