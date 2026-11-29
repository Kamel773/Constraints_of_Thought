import cadquery as cq
outer_diameter = 1.5
ring_thickness = 0.203459
height = 0.00656
inner_diameter = outer_diameter - 2 * ring_thickness
# Create the ring profile on the YZ plane ("XZ" in CadQuery)
ring_profile = (
    cq.Workplane("XZ")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)
# Extrude the ring along the x-axis (which is normal to the XZ plane)
result = ring_profile.extrude(height, both=False)
# Position the ring so its center aligns with the midpoint of its height along the x-axis
result = result.translate((height / 2, 0, 0))
result.val().exportStl("MCTS_with_CoT.stl")