import cadquery as cq

# Parameters
rect_length = 0.875   # length along X
rect_width = 0.15     # width along Y
fillet_radius = 0.25
extrude_height = 1.5
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_padding = -0.639071  # negative padding as per description

# 1. Sketch the rectangle
part = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
)

# 2. Fillet the two corners on the same long edge (top long edge, Y = +width/2)
#    Use correct CadQuery string selectors for vertices (with tolerances - use Fuzzy selector)
vertex_epsilon = 1e-6  # Small offset for selector tolerance

# Select both vertices at the top long edge: (X = +rect_length/2, Y = +rect_width/2), (X = -rect_length/2, Y = +rect_width/2)
part = (
    part.vertices(
        (
            cq.selectors.NearestToPointSelector((rect_length/2, rect_width/2)),
            cq.selectors.NearestToPointSelector((-rect_length/2, rect_width/2))
        )
    )
    .fillet(fillet_radius)
)

# 3. Extrude
solid = part.extrude(extrude_height)

# 4. Create two circular holes on the same side as the rounded corners
hole_z = extrude_height/2 + hole_padding  # Apply negative padding in Z (height)
hole_x1 = -rect_length/2 + hole_padding   # Near left rounded corner
hole_x2 =  rect_length/2 - hole_padding   # Near right rounded corner

hole_positions = [
    (hole_x1, hole_z),
    (hole_x2, hole_z)
]

# Select the face at Y = +rect_width/2 and make holes at calculated positions
# 'faces(\'>Y\')' selects the face with largest Y value.
solid = solid.faces('>Y').workplane(centerOption='center').pushPoints(hole_positions).hole(hole_diameter)

# Export as STL
solid.val().exportStl("MCTS.stl")