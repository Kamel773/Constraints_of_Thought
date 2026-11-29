import cadquery as cq
import math

# --- Parameters ---
hex1_side = 1.15342
hex2_side = 0.865066
hex3_side = 0.576711
tri_side = 0.395284  # We'll solve for this from the effective radius

hex1_height = 0.249723
hex2_height = 0.199778
hex3_height = 0.099889
tri_height = 0.079911

# Helper function: side length to circumscribed radius (for regular polygons)
def side_to_radius(side, n):
    return side / (2 * math.sin(math.pi / n))

def triangle_side_from_radius(r):
    return r * 2 * math.sin(math.pi / 3)

# Step 1: Base Hexagon
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * side_to_radius(hex1_side, 6))
    .extrude(hex1_height)
)

# To ensure each .workplane() is only on the single largest +Z face, select the largest face only.
def select_top_face(obj):
    # Select only the largest +Z face (by area).
    faces = obj.faces("+Z").vals()
    if not faces:
        raise ValueError("No +Z faces found.")
    # Get the face with largest area
    top_face = max(faces, key=lambda f: f.Area())
    # Return Workplane on that face, using faceObject argument
    return cq.Workplane(obj.plane, obj, faceObject=top_face)

# Step 2: Second Hexagon (rotated)
result = (
    select_top_face(result)
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 15))
    .polygon(6, 2 * side_to_radius(hex2_side, 6))
    .extrude(hex2_height)
)

# Step 3: Third Hexagon (rotated differently)
result = (
    select_top_face(result)
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 30))
    .polygon(6, 2 * side_to_radius(hex3_side, 6))
    .extrude(hex3_height)
)

# Step 4: Triangle (rotated again)
# Given: effective radius = 0.228054
tri_radius = 0.228054
tri_side = triangle_side_from_radius(tri_radius)

result = (
    select_top_face(result)
    .workplane(centerOption="CenterOfMass")
    .transformed(rotate=(0, 0, 10))
    .polygon(3, 2 * tri_radius)
    .extrude(tri_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
