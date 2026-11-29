import cadquery as cq

# Parameters
t_base = 0.75      # base length of triangle (Z direction)
t_height = 0.75    # height of triangle (X direction)
thickness = 0.03   # extrusion thickness (Y direction)

# Step 1: Sketch a right triangle in the ZX plane (workplane 'XZ')
triangle = (
    cq.Workplane("XZ")
    .polyline([
        (0, 0),                       # Vertex 1 (origin)
        (t_base, 0),                  # Vertex 2 (along Z)
        (0, t_height),                # Vertex 3 (along X)
        (0, 0)                        # Close back to Vertex 1
    ])
    .close()
)

# Step 2: Extrude the triangle by 'thickness' along Y-axis
prism = triangle.extrude(thickness)

# Step 3: Translate the prism along Y-axis to center it about Y=0
prism = prism.translate((0, -thickness/2, 0))

# Export as STL
prism.val().exportStl("MCTS.stl")