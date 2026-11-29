from cadquery import cq

# Create a cylinder with a diameter of 0.375 units and a height of 0.691189 units
result = cq.Workplane("XY").circle(0.375 / 2).extrude(0.691189)

# Define the cutting plane by creating a sketch that includes points at the base and top of the cylinder,
# with the top point offset by 0.208765 units to facilitate the angled cut.
cutting_plane = (
    cq.Workplane("XY")
   .moveTo(-0.375 / 2, -0.375 / 2)
   .lineTo(0.208765 - 0.375 / 2, 0.691189 - 0.375 / 2)
   .lineTo(0.375 / 2, -0.375 / 2)
   .close()
   .extrude(0.1, both=True)
)

# Extrude the cutting plane sketch through the cylinder to slice it at the desired angle,
# removing approximately one-third of the material.
result = result.cut(cutting_plane)

# Rotate and adjust the final object for proper orientation and positioning
result.val().exportStl("MCTS.stl")