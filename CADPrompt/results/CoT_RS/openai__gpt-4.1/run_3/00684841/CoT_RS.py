import cadquery as cq
import math

# Parameters
theta1 = math.radians(20)  # Minor sector angle (e.g., 20 degrees)
r_outer = 0.18
r_inner = 0.18 - 0.0075  # Slightly smaller for hollowing, say wall thickness = 0.0075

# Path rectangle dimensions (long and very thin)
rect_w = 0.0075
rect_h = 0.750037
rect_center = (-0.00375, 0)

# 1. Create sector profile (outer)
sketch1 = (
    cq.Sketch().segment((0, 0), (r_outer, 0))
    .arc((0, 0), r_outer, 0, math.degrees(theta1))
    .close()
)

# Convert Sketch to Workplane on XZ and generate a face
outer_sector = (
    cq.Workplane("XZ")
    .placeSketch(sketch1)
    .faces()  # Select the face that was just created
    .val()
)

# 2. Create path as rectangle on XY, centered at (-0.00375, 0)
# Use the center of one long side as path for sweep, use top edge of rectangle
# So path is a line instead of a face!
#
# Correction: For sweep in CadQuery, you need a closed wire (typically an Edge or Wire, not just a Face).
# However, you also need the PROFILE to be the first thing on the stack, not added to Workplane, before sweep.
# The main problem here is using .add(outer_sector): sweep expects a wire/face as the current Workplane object, not an added solid.
# The correct idiom is to create the profile (with Workplane or Sketch),
# then sweep the profile along the path (which is a wire).
# So we reconstruct the solution using CQ Workplane methods directly, not with .add().

# Create the sector profile as a wire on XZ
outer_profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(r_outer, 0)
    .radiusArc((r_outer*math.cos(theta1), r_outer*math.sin(theta1)), -r_outer)
    .lineTo(0, 0)
    .close()
)

# Create the path as a line on XY, centered at (-0.00375, 0), top edge of rectangle
path = (
    cq.Workplane("XY")
    .center(rect_center[0], rect_center[1])
    .moveTo(-rect_w/2, rect_h/2)
    .lineTo(rect_w/2, rect_h/2)
)

# 3. Sweep the outer sector along the path
outer_swept = outer_profile.sweep(path, multisection=False)

# 4. Create inner sector (slightly smaller radius)
inner_profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(r_inner, 0)
    .radiusArc((r_inner*math.cos(theta1), r_inner*math.sin(theta1)), -r_inner)
    .lineTo(0, 0)
    .close()
)

# 5. Sweep inner sector along the same path
inner_swept = inner_profile.sweep(path, multisection=False)

# 6. Cut the inner_swept from the outer_swept to make a hollow sector
hollow_sector = outer_swept.cut(inner_swept)

# 7. Translate and rotate the final object
final_obj = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# 8. Export as STL
final_obj.val().exportStl("CoT_RS.stl")
