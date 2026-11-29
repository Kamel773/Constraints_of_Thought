from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.448905 units and a width of 0.75 units on the work plane.
result = cq.Workplane("XY").rect(0.448905, 0.75)

# Step 2: Create two symmetrical rectangular holes with rounded corners within the sketched rectangle,
# each with dimensions of approximately 0.328467 units in length and 0.229927 units in width,
# and spaced 0.104015 units apart about the vertical centerline.
hole1 = result.rect(0.328467, 0.229927).translate((0.104015/2 + 0.328467/2, 0, 0)).fillet(0.01)
hole2 = result.rect(0.328467, 0.229927).translate((-0.104015/2 - 0.328467/2, 0, 0)).fillet(0.01)
result = result - hole1 - hole2

# Step 3: Extrude the sketch with the rectangular holes to a depth of 0.136861 units to form the 3D cinder block-like object.
result = result.extrude(0.136861)

# Step 4: Position the resulting 3D object in the desired location and orientation within the CAD environment.
# Since no specific location or orientation is given, we will leave the object at the origin.
result.val().exportStl("MCTS.stl")