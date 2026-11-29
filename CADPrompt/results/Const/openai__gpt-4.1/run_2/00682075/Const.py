import cadquery as cq

# Step 1: Define base rectangle (first step)
base_length = 0.75
base_height = 0.5

# Step 2: Define middle step rectangle (second step)
middle_length = base_length - 0.25  # 0.5
middle_height = 0.5

# Step 3: Define top step rectangle (third step)
top_length = base_length - 0.25 * 2  # 0.25
top_height = 0.5

# The profile will be constructed from points, starting from lower left and going clockwise
# All rectangles are left-aligned and stacked on top of each other

# Base (bottom step) coordinates
p0 = (0, 0)
# Lower-right of base
p1 = (base_length, 0)
# Upper-right of base
p2 = (base_length, base_height)
# Upper-right of middle step
p3 = (middle_length, base_height)
# Upper-right of middle step (top)
p4 = (middle_length, base_height * 2)
# Upper-right of top step
p5 = (top_length, base_height * 2)
# Upper-right of top step (top)
p6 = (top_length, base_height * 3)
# Upper-left of top step (top)
p7 = (0, base_height * 3)
# Lower-left of top step
p8 = (0, base_height * 2)
# Lower-left of middle step
p9 = (0, base_height)

# Sequence of points to form the closed profile
profile_pts = [
    p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p0
]

# Step 4: Create the closed profile using the polyline
profile = cq.Workplane("XY").polyline(profile_pts).close()

# Step 5: Extrude the profile by 0.25 units
thickness = 0.25
pedestal = profile.extrude(thickness)

# Step 6: Translate the object to the specified position
final_obj = pedestal.translate((0.375, -0.25, -0.020659))

# Export as STL
final_obj.val().exportStl("Const.stl")