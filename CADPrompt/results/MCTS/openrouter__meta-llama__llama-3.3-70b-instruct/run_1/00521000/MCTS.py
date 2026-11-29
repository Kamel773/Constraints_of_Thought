from cadquery import cq

# Step 1: Create a sketch of the ring's cross-section
ring_sketch = cq.Sketch('XY')
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
ring_sketch.circle(outer_diameter / 2)
ring_sketch.circle(inner_diameter / 2)

# Step 2: Extrude the sketch of the ring's cross-section to create the 3D ring shape
ring = ring_sketch.extrude(0.010714)

# However, the above line needs to be corrected. The correct method to use is cq.Workplane().sketch().circle().extrude() or cq.Workplane().circle().extrude(). The issue arises from trying to extrude a sketch object directly.
# Here is the corrected version:
ring = (cq.Workplane('XY')
      .sketch()
      .circle(outer_diameter / 2)
      .circle(inner_diameter / 2)
      .extrude(0.010714))

# Step 3: Create three small circular holes within the ring
hole_diameter = 0.105429
radius_from_center = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)
holes_sketch = cq.Sketch('XY')
holes_sketch.circle(hole_diameter / 2)
holes = (cq.Workplane('XY')
        .sketch()
        .circle(hole_diameter / 2)
        .array(polarArray=(3, 0, 360, 120))
        .extrude(0.010714))
ring = ring.cut(holes)

# Rotate the final object by -90 degrees around the Z-axis
ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# Save the output as an STL file
ring.val().exportStl('MCTS.stl')