import cadquery as cq
# Create the box
result = cq.Workplane('XY').box(1.5, 0.004152, 0.720946)
# Safely select only those edges that can support a fillet of specified radius.
# The Y dimension is very thin, so many edges cannot be filleted by this radius.
# We'll select only the long vertical edges (the Z-aligned ones):
# Select vertical edges parallel to the Z axis
vertical_edges = result.edges('|Z')
# Check if any vertical edges exist
if len(vertical_edges.vals()) > 0:
    # Only fillet if filleting is possible (i.e., at least one edge, and radius is safe)
    try:
        result = vertical_edges.fillet(0.004)  # Use a smaller radius
    except Exception as e:
        print(f"Fillet failed: {e}. Proceeding without fillet.")
# Export to STL
result.val().exportStl('CoV.stl')