import cadquery as cq

base = 0.037173
height = 0.759401
thickness = 0.015931
frame = 0.01

# Define outer triangle
outer_pts = [(0, 0), (base, 0), (0, height)]

# Create the outer wire, then face, then extrude to solid
outer = cq.Workplane('XY').polyline(outer_pts).close().consolidateWires().faces().first().extrude(thickness)

# Create the inner (offset) wire, then face, then extrude to solid
inner = cq.Workplane('XY').polyline(outer_pts).close().offset2D(-frame).consolidateWires().faces().first().extrude(thickness)

# Cut the inner solid from the outer solid
rack = outer.cut(inner)

# Export as STL
rack.val().exportStl('CoV.stl')