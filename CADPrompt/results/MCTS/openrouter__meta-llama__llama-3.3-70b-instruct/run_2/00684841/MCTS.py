from cadquery import cq

# Step 1: Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane.
result = (cq.Workplane("XZ")
             .moveTo(0, 0.18)
             .threePointArc((0, 0), (0.18, 0))
             .close()
              )

# Step 2: Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane.
path = (cq.Workplane("XY")
         .rect(0.0075, 0.750037, centered=True)
         .translate((-0.00375, 0))
          )
result = result.sweep(path)

# Step 3: Create a sketch of another sector, centered at the same point, but with a marginally smaller radius, and place it on the original object to prepare for negative extrusion.
inner_sector = (cq.Workplane("XZ")
                 .moveTo(0, 0.179)
                 .threePointArc((0, 0), (0.179, 0))
                 .close()
                  )
inner_path = (cq.Workplane("XY")
               .rect(0.0075, 0.750037, centered=True)
               .translate((-0.00375, 0))
                )
inner_sweep = inner_sector.sweep(inner_path)
result = result.cut(inner_sweep)

# Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis.
result = result.translate((0.180047, -0.375015, 0)).rotate(cq.Vector(0, 0, 1), 180)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")