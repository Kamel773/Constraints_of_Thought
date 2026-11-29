import cadquery as cq

# Step 1: Define outer cylinder parameters
outer_diameter = 1.5
height = 0.26068

# Step 2: Calculate inner diameter
thickness = 0.013033
inner_diameter = outer_diameter - 2 * thickness

# Step 3: Create the outer cylinder (centered at origin, along Z)
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 4: Create and subtract the inner cylinder to make a ring
ring = outer_cylinder.faces("<Z").workplane().circle(inner_diameter / 2).cutThruAll()

# Step 5: Reorient the ring so its axis runs along the Y axis
# Rotate from Z-axis to Y-axis: rotate about X by 90 degrees
ring_y_axis = ring.rotate((0,0,0), (1,0,0), 90)

# Export as STL
ring_y_axis.val().exportStl("Const.stl")