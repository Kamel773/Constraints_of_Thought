import cadquery as cq

# Parameters
outer_diameter = 0.503822
inner_diameter = 0.426316
cylinder_height = 0.75
hollow_height = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
rod_top_margin = 0.049342

# Create the outer cylinder (bucket)
bucket = cq.Workplane("XY").circle(outer_diameter/2).extrude(cylinder_height)

# Hollow out the cylinder (leave bottom thickness)
bucket = bucket.faces("<Z").workplane().circle(inner_diameter/2).extrude(-hollow_height)

# Calculate the vertical position for the rod (distance from bottom)
rod_z_pos = cylinder_height - rod_top_margin - (rod_diameter/2)

# Create the handle rod and position it through the cylinder
rod = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=rod_z_pos)
    .center(0, 0)
    .circle(rod_diameter/2)
    .extrude(rod_length, both=True)
)

# Assemble the bucket and rod
result = bucket.union(rod.translate((0, 0, 0)).rotate((0,0,0), (0,1,0), 90))

# Export to STL
result.val().exportStl("ToT.stl")