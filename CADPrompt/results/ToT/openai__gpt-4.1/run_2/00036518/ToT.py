import cadquery as cq

# Cylinder parameters
diameter = 0.375
height = 0.691189

# Create the base cylinder
cyl = cq.Workplane("XY").circle(diameter/2).extrude(height)

# The slicing plane:
# Want to remove about one-third of the cylinder with an angled plane.
# The plane passes through:
# - The point (-(diameter/2), 0, 0)  (on the base)
# - The point (diameter/2, 0, 0)  (on the base, opposite)
# - The point (-(diameter/2) + 0.208765, 0, height) (on the top, offset along x)
# We'll make a large box that covers the unwanted third, then cut it away.

# Calculate points
x0 = -diameter/2
x1 = diameter/2
# On the top, move inwards by 0.208765 along x from the left
x_top = x0 + 0.208765

# Create a large box angled as a cutter
# We'll define a thin wedge using a lofted profile
wedge_length = diameter * 2
wedge_width = diameter * 2

# Define the two profiles for the wedge
offset = 0.001  # small offset to ensure complete cut
p1 = [ (x0-offset, -wedge_width, 0), (x1+offset, -wedge_width, 0), (x1+offset, wedge_width, 0), (x0-offset, wedge_width, 0) ]
p2 = [ (x_top, -wedge_width, height+offset), (x1+offset, -wedge_width, height+offset), (x1+offset, wedge_width, height+offset), (x_top, wedge_width, height+offset) ]

# Make the wedge
wedge = (
    cq.Workplane("XY")
      .polyline(p1).close().workplane(offset=height+offset)
      .polyline(p2).close()
      .loft(combine=True)
)

# Subtract the wedge from the cylinder
result = cyl.cut(wedge)

# Rotate for proper orientation (if needed)
# For this example, let's keep it as is

# Export to STL
result.val().exportStl("ToT.stl")