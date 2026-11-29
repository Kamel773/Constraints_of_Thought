import cadquery as cq
import math

# Parameters
side_length = 1.00328
num_sides = 8
extrude_height = 0.271665
rotate_z_deg = 22.4
rotate_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Calculate the circumradius of the regular octagon
circumradius = side_length / (2 * math.sin(math.pi / num_sides))

# Create a regular octagon and extrude
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * circumradius)
    .extrude(extrude_height)
)

# Optional: Confirm extrusion height (raise error if not as expected)
actual_height = result.val().BoundingBox().zlen
if not math.isclose(actual_height, extrude_height, abs_tol=1e-6):
    raise ValueError(f"Extrusion height mismatch: {actual_height} vs {extrude_height}")

# Apply rotations
result = result.rotate((0,0,0), (0,0,1), rotate_z_deg)
result = result.rotate((0,0,0), (1,0,0), rotate_x_deg)

# Translate to final position
result = result.translate(translate_vec)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
