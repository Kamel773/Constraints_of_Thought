from cadquery import cq

# Create a cylinder with specified dimensions
result = (cq.Workplane("XY")
             .circle(0.375 / 2)
             .extrude(0.691189)
             )

# Define the cutting plane for slicing the cylinder
plane = cq.Workplane("XY")
points = [(0, -0.375/2, 0), (0.208765, 0.375/2, 0.691189), (0, 0.375/2, 0)]
wire = plane.polyline(points)
face = wire.close()
plane = face.extrude(0.1)

# Slice the cylinder using the defined cutting plane
result = result.cut(plane)

# Rotate the sliced cylinder for proper orientation
result = result.rotate((1, 0, 0), (0, 0, 0), 90)

# Adjust the final object for positioning
result = result.translate((0, 0, 0))

# Export the final object as STL file
result.val().exportStl("Const.stl")