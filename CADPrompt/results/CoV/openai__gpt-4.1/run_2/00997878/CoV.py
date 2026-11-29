import cadquery as cq

# Parameters
length = 0.448905
width = 0.75
height = 0.136861
hole_len = 0.328467
hole_wid = 0.229927
hole_spacing = 0.104015
corner_radius = 0.02
x_offset = (hole_len / 2) + (hole_spacing / 2)

# Main body
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Create holes WITHOUT fillet first (must be a solid to fillet)
holes = (
    cq.Workplane('XY')
      .pushPoints([(-x_offset, 0), (x_offset, 0)])
      .rect(hole_len, hole_wid)
      .extrude(height + 0.01)
)
# Fillet hole edges AFTER extrude (hole is now a solid)
holes = holes.edges().fillet(corner_radius)

# Cut holes from body
result = result.cut(holes)

# Export to STL
result.val().exportStl('CoV.stl')