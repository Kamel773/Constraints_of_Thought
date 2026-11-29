import cadquery as cq
import math

# Step 1: Sketch a regular hexagon with 6 sides and a side length of 1.47802 units on the XY plane.
# Calculate the radius of the circumscribed circle for the hexagon
def hex_radius(side_length):
    # For a regular hexagon, R = s / (2 * sin(pi/6)) = s / 1
    # But actually, circumscribed radius R = s / (2 * sin(pi/6)) = s / 1
    # But sin(pi/6) = 0.5, so R = s / (2*0.5) = s / 1 = s
    # Actually, the correct formula is R = s / (2 * sin(pi/n)), n=6
    # so R = s / (2 * sin(pi/6)) = s / (2 * 0.5) = s / 1 = s
    return side_length / (2 * math.sin(math.pi / 6))

side_length = 1.47802
hex_radius_value = hex_radius(side_length)

# Create the base hexagon
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius_value)  # polygon expects flat-to-flat distance (diameter), so multiply radius by 2
    .extrude(0.5)
)

# Step 3: Sketch a circle with a diameter of 1.2 units on the top face of the extruded hexagon, centered at the origin.
cylinder = (
    hexagon
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(1.2 / 2)
    .extrude(0.25)
)

# Export the result as STL
cylinder.val().exportStl("MCTS.stl")