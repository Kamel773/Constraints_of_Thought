import cadquery as cq

# Create the box
result = cq.Workplane('XY').box(1.5, 0.004152, 0.720946)

# Attempt to fillet only if there are any edges to fillet
edges = result.edges('|X')
if len(edges.objects) > 0:
    try:
        result = edges.fillet(0.004152 / 2)  # Use smaller fillet, must be < half the smallest edge
    except Exception as e:
        print(f'Fillet operation failed: {e}')

# Export to STL
result.val().exportStl('CoV.stl')