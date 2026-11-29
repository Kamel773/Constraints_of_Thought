from cadquery import cq

d = 0.059646  # diameter of the large cylinder
h = 0.750036  # height of the large cylinder

# Create the large cylinder
large_cylinder = cq.Workplane("XY").circle(d/2).extrude(h)

# Create the smaller cylinder
small_d = d / 2  # diameter of the smaller cylinder
small_h = h * 5  # height of the smaller cylinder
small_cylinder = cq.Workplane("XY").circle(small_d/2).extrude(small_h)

# Position the smaller cylinder at the bottom of the large cylinder
combined = large_cylinder.union(small_cylinder.translate(cq.Vector(0, 0, -small_h)))

# Export the combined object as an STL file
combined.val().exportStl("Const.stl")