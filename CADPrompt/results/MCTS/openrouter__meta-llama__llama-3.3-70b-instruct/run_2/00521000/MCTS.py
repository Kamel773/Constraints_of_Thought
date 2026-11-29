from cadquery import cq

# Define the parameters
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
height = 0.010714
hole_diameter = 0.105429
radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Step 1: Create a sketch of the ring's cross-section
ring = cq.Workplane("XY").circle(outer_diameter / 2).circle(inner_diameter / 2)

# Step 2: Extrude the sketch of the ring's cross-section to create the 3D ring shape
ring = ring.extrude(height)

# Step 3: Create three small circular holes within the ring
holes = (
    cq.Workplane("XY")
   .moveTo(radius, radius)
   .circle(hole_diameter / 2)
   .extrude(height)
   .union(
        cq.Workplane("XY")
       .moveTo(radius / 2, -radius * 3 ** 0.5 / 2)
       .circle(hole_diameter / 2)
       .extrude(height)
    )
   .union(
        cq.Workplane("XY")
       .moveTo(-radius / 2, -radius * 3 ** 0.5 / 2)
       .circle(hole_diameter / 2)
       .extrude(height)
    )
)

# Cut out the holes from the ring
ring = ring.cut(holes)

# Step 4: Rotate the resulting object by -90 degrees around the Z-axis
ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# Save the output as an STL file
ring.val().exportStl("MCTS.stl")