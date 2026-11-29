import cadquery as cq
import math

# Parameters
gap1 = 0.249723  # Height of first hex
hex1_side = 1.15342
hex2_side = 0.865066
gap2 = 0.199778
hex3_side = 0.576711
gap3 = 0.099889
tri_effective_radius = 0.228054  # Given directly
gap4 = 0.079911

# Helper function to make a regular polygon centered at (0,0)
def regular_polygon(n_sides, side_length):
    # Radius to vertex
    angle = math.pi / n_sides
    radius = side_length / (2*math.sin(math.pi/n_sides))
    pts = [
        cq.Vector(
            radius * math.cos(2*math.pi*i/n_sides),
            radius * math.sin(2*math.pi*i/n_sides)
        )
        for i in range(n_sides)
    ]
    # Make it closed by connecting the last point to the first
    pts.append(pts[0])
    return pts

# Step 1: Sketch base hexagon
hex1 = (
    cq.Workplane("XY")
    .polyline(regular_polygon(6, hex1_side)).close()
    .extrude(gap1)
)

# Step 2: Sketch and extrude second hexagon, rotated so vertices don't align
rotation2 = 360/12  # 30 degrees / 2 = 15 degrees
hex2 = (
    hex1.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(rotate=(0,0,rotation2))
    .polyline(regular_polygon(6, hex2_side)).close()
    .extrude(gap2)
)

# Step 3: Sketch and extrude third hexagon, rotated again
rotation3 = 360/18  # 20 degrees
hex3 = (
    hex2.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(rotate=(0,0,rotation3))
    .polyline(regular_polygon(6, hex3_side)).close()
    .extrude(gap3)
)

# Step 4: Sketch and extrude triangle on top, rotated for misalignment
rotation4 = 360/9  # 40 degrees
triangle = (
    hex3.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(rotate=(0,0,rotation4))
    .polygon(3, 2*tri_effective_radius)  # .close() removed, polygon() already creates closed profile
    .extrude(gap4)
)

# Export as STL
triangle.val().exportStl("MCTS.stl")