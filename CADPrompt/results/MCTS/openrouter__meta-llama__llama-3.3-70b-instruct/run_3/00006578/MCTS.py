from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 1.02857 units in width to serve as the base of the prism.
result = cq.Workplane("XY").rect(1.5, 1.02857)

# Step 2: Extrude the base sketch to a height of 0.17143 units to create the rectangular prism.
result = result.extrude(0.17143)

# Step 3 & 4: Create four circular holes on the top face of the prism, each positioned close to a corner and inset from the edges by the specified distances, using the given diameter for the holes.
result = (result
  .faces(">Z").workplane()
  .hole(0.095635 / 2)
  .translate((1.5 - 0.263507 - 0.095635 / 2, 1.02857 - 0.219429 - 0.095635 / 2, 0))
  .hole(0.095635 / 2)
  .translate((0.263507 + 0.095635 / 2, 1.02857 - 0.219429 - 0.095635 / 2, 0))
  .hole(0.095635 / 2)
  .translate((-1.5 + 0.263507 + 0.095635 / 2, 1.02857 - 0.219429 - 0.095635 / 2, 0))
  .hole(0.095635 / 2)
)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")