import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_height = 0.140625
diameter = 0.380469
radius = diameter / 2
padding = 0.118359

# Start with the rectangular prism (lego block base)
lego = cq.Workplane("XY").box(length, width, height)

# Calculate cylinder centers (along the length of the block)
cyl_center_y = 0  # centered along width
distance_between_centers = length - 2 * padding - diameter
cyl1_center_x = -distance_between_centers / 2
cyl2_center_x = distance_between_centers / 2
cyl_center_z = -height / 2 - cyl_height / 2  # at the bottom of the block

# Add two cylinders symmetrically at the bottom
lego = lego.union(
    cq.Workplane("XY")
      .center(cyl1_center_x, cyl_center_y)
      .workplane(offset=cyl_center_z)
      .circle(radius)
      .extrude(cyl_height)
)
lego = lego.union(
    cq.Workplane("XY")
      .center(cyl2_center_x, cyl_center_y)
      .workplane(offset=cyl_center_z)
      .circle(radius)
      .extrude(cyl_height)
)

# Export as STL
lego.val().exportStl("CoT.stl")
