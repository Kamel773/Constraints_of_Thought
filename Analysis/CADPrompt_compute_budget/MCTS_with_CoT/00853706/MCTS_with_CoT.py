import cadquery as cq
import math

# Parameters
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
tri_radius = 0.228054
tri_height = 0.079911

# Helper function to make a regular polygon at origin
# n_sides: number of sides
# side: side length
# rotate_deg: rotation in degrees
# Returns: a Workplane with the polygon

def regular_polygon(wp, n_sides, side, rotate_deg=0):
    # Calculate the circumradius
    R = side / (2 * math.sin(math.pi / n_sides))
    # Vertices
    pts = [
        (
            R * math.cos(2 * math.pi * i / n_sides + math.radians(rotate_deg)),
            R * math.sin(2 * math.pi * i / n_sides + math.radians(rotate_deg))
        )
        for i in range(n_sides)
    ]
    return wp.polyline(pts + [pts[0]])

# Step 1: Base hexagon
result = cq.Workplane("XY")
result = regular_polygon(result, 6, hex1_side, rotate_deg=0).close()

# Step 2: Extrude base hexagon
result = result.extrude(hex1_height)

# Step 3: Second hexagon on top, rotated so vertices do not align
second_hex_rotation = 15  # degrees (arbitrary, but not 0 or 60)
result = result.faces("<Z").workplane(centerOption="CenterOfMass")
result = regular_polygon(result, 6, hex2_side, rotate_deg=second_hex_rotation).close()
result = result.extrude(hex2_height)

# Step 4: Third hexagon on top, rotated differently
third_hex_rotation = 30  # degrees (ensure different from below)
result = result.faces("<Z").workplane(centerOption="CenterOfMass")
result = regular_polygon(result, 6, hex3_side, rotate_deg=third_hex_rotation).close()
result = result.extrude(hex3_height)

# Step 5: Triangle on top, rotated again
triangle_rotation = 20  # degrees (arbitrary, ensure not aligned with hex below)
result = result.faces("<Z").workplane(centerOption="CenterOfMass")
result = regular_polygon(result, 3, 2*tri_radius*math.sin(math.pi/3), rotate_deg=triangle_rotation).close()
result = result.extrude(tri_height)

# Export
result.val().exportStl("MCTS_with_CoT.stl")