import cadquery as cq
import math

# Step 1: Create the first rectangular base with specified dimensions
base1_length = 1.40217
base1_width = 0.062517
base1_height = 0.75

# Step 2: Position the first rectangle so its bottom face is on the XY plane
base1 = (
    cq.Workplane("XY")
    .rect(base1_length, base1_width, centered=True)
    .extrude(base1_height)
)

# Step 3: Create a second rectangle with smaller width and slightly shorter length, to sit atop the first
rect2_length = 1.27174
rect2_width = 0.103421
rect2_height = 0.75

# Step 4: Align the second rectangle centrally on top of the first rectangle
# Use .faces("+Z").workplane(centerOption="CenterOfMass") to ensure a single coplanar face is selected
rect2 = (
    base1.faces("<Z")  # Select ONLY the top face (lowest Z+, avoids co-planarity selection issues)
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect2_length, rect2_width, centered=True)
    .extrude(rect2_height)
)

# Step 5: Create an isosceles trapezoid on top of the second rectangle with a wider base and smaller top
trapezoid_base_width = 1.33696
trapezoid_top_width = trapezoid_base_width - 0.05  # slightly smaller than base
trapezoid_height = 0.75
trapezoid_depth = rect2_width + 0.02  # slightly longer than rect2's width
trapezoid_angle_deg = 72  # provided, but not used directly

# Coordinates for the trapezoid profile (2D, in X-Y)
hw_base = trapezoid_base_width / 2
hw_top = trapezoid_top_width / 2
h = trapezoid_height
profile_pts = [
    (-hw_base, 0),
    (hw_base, 0),
    (hw_top, h),
    (-hw_top, h),
]

# Step 6: Position the trapezoid so its base sits on top of the second rectangle and is wider than the rectangle's width
# Use .faces("<Z") for top face (lowest Z+)
trapezoid = (
    rect2.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polyline(profile_pts)
    .close()
    .extrude(trapezoid_depth, both=True)
)

# Final object is the union of all three parts
total = trapezoid

# Export as STL
total.val().exportStl("Const.stl")