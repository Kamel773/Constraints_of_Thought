from cadquery import cq

# Step 1: Sketch two overlapping circles with a radius of 0.489821 units, positioning their centers 0.260308 units apart along the x-axis.
result = (cq.Workplane("XY")
            .circle(0.489821).extrude(0.006808)
            .translate((0.260308, 0, 0))
            .circle(0.489821).extrude(0.006808)
            .union(
                cq.Workplane("XY")
                .circle(0.489821).extrude(0.006808)
            )
           )

# Step 2: Sketch two smaller overlapping circles with a radius of 0.319623 units, centered at the same points as the larger circles, to serve as cutouts for the original shape.
cutout1 = (cq.Workplane("XY")
             .circle(0.319623).extrude(0.006808)
            )
cutout2 = (cq.Workplane("XY")
             .circle(0.319623).extrude(0.006808)
             .translate((0.260308, 0, 0))
            )

# Step 3: Extrude the resulting 2D shape, after combining the larger circles and subtracting the smaller cutout circles, to a height of 0.006808 units to form the 3D object.
result = result.cut(cutout1).cut(cutout2)

# Step 4: Position the resulting 3D object in the desired orientation and location within the CAD environment.
# No specific positioning is required in this case, so we proceed to export the result.
result.val().exportStl("MCTS.stl")