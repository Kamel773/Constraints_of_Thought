# Import the necessary library
from cadquery import cq

# Step 1: Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane.
result = (cq.Workplane("XZ")
            .moveTo(0.18, 0)
            .arc((0, 0), (-0.18, 0), (-0.18, -0.18))
             )

# Step 2: Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane.
result = (result
        .extrude((0.0075, 0), (0.0075, 0.750037))
         )

# Step 3: Create a sketch of another sector, centered at the same point, but with a marginally smaller radius, and place it on the original object to define the inner boundary for cutting out the inside.
inner_sector = (cq.Workplane("XZ")
                .moveTo(0.179, 0)
                .arc((0, 0), (-0.179, 0), (-0.179, -0.179))
                 )

# Step 4: Negatively extrude the second sketch through the original object to cut out the inside and then translate and rotate the resulting object to the specified position and orientation.
result = (result
        .cut(inner_sector.extrude((0.0075, 0), (0.0075, 0.750037)))
        .translate((0.180047, -0.375015, 0))
        .rotate((0, 0, 1), 180)
         )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")