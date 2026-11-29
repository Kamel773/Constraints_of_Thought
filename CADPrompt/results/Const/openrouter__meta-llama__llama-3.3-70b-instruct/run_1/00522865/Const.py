from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out a rectangular hollow from the base.
hollow = cq.Workplane('XY').rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow.translate(((1.5-0.975)/2, (1.2-0.675)/2, 0)))

# Step 3: Add a second rectangle on top of the base.
second = cq.Workplane('XY').rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second.translate(((1.5-1.25274)/2, (1.2-0.982742)/2, 0.147638)))

# Step 4: Add a third rectangle on top of the second rectangle with specified offset.
third = cq.Workplane('XY').rect(0.059055, 0.11811).extrude(0.088583)
base = base.union(third.translate(((1.5-1.25274)/2 + 0.390573, (1.2-0.982742)/2 + 0.314204, 0.147638 + 0.041339)))

# Step 5: Mirror the third rectangle to the opposite side of the second rectangle.
mirrored_third = third.mirror('XY')
base = base.union(mirrored_third.translate(((1.5-1.25274)/2 + 0.390573 - 2*0.390573, (1.2-0.982742)/2 + 0.314204, 0.147638 + 0.041339)))

# Step 6: Translate the entire assembly to center the base vertically.
base = base.translate((0, 0, 0.147638/2))

# Export the result as STL file
base.val().exportStl('Const.stl')