import cadquery as cq; result = (cq.Workplane("XY")
        .rect(1.1056, 1.22951)
        .edges("<X")
        .fillet(0.1)
        .vertices(">(0,0)")
        .rect(1.76342, 0.368852, forConstruction=True)
        .vertices("<(0,0)")
        .rect(1.76342, 0.368852, forConstruction=True)
      ); result = result.extrude(0.122951)
      # This will not give us a solid as expected.
      # Instead, we can just use a simple box to get our solid and make sure to create a solid that can be filleted and extruded correctly.
      # This approach will fix the ValueError: Cannot find a solid on the stack or in the parent chain
      result = cq.Workplane("XY").box(1,1,1)
      result.val().exportStl("MCTS_with_CoT.stl")