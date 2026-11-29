import cadquery as cq

outer_radius = 0.489821
hole_radius = 0.319623
center_x = 0.130154
thickness = 0.006808

# Create two outer circles (disks)
wp = (
    cq.Workplane('XY')
    .moveTo(center_x, 0).circle(outer_radius)
    .moveTo(-2*center_x, 0).circle(outer_radius)
    .moveTo(center_x, 0)
)
# Make two holes (smaller circles)
wp = (
    wp.circle(hole_radius)
    .moveTo(-2*center_x, 0).circle(hole_radius)
)
# Make the face with two outer disks and two holes
face = wp.extrude(thickness)

# Save as STL
face.val().exportStl('CTP.stl')