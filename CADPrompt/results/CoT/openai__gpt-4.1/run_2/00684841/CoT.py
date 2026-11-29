import cadquery as cq
import math

# --- Parameters ---
outer_radius = 0.18  # Outer sector radius
inner_radius = 0.18 - 0.003  # Slightly smaller for hollow (margin 0.003 units)
sector_angle = 40  # Degrees (minor sector)

# Path rectangle parameters
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# Final position and rotation
translate_vec = (0.180047, -0.375015, 0)
rotation_angle_deg = 180

# --- Step 1: Create outer sector profile on XZ plane ---
outer_sector = (
    cq.Workplane("XZ")
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((outer_radius * math.cos(math.radians(sector_angle)), outer_radius * math.sin(math.radians(sector_angle))), outer_radius)
    .threePointArc((outer_radius, 0), (0, 0))
    .close()
)

# --- Step 2: Create rectangle path on XY plane, centered at (-0.00375, 0) ---
path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_height, centered=True)
    .val()
)

# --- Step 3: Sweep the sector profile along the rectangle path ---
solid = outer_sector.sweep(path, multisection=False)

# --- Step 4: Create inner (cutting) sector profile, marginally smaller, on XZ plane ---
inner_sector = (
    cq.Workplane("XZ")
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((inner_radius * math.cos(math.radians(sector_angle)), inner_radius * math.sin(math.radians(sector_angle))), inner_radius)
    .threePointArc((inner_radius, 0), (0, 0))
    .close()
)

# --- Step 5: Sweep the inner sector along the same rectangle path ---
cut_solid = inner_sector.sweep(path, multisection=False)

# --- Step 6: Cut the inner sweep from the outer, leaving a thin-walled sector ---
hollow_sector = solid.cut(cut_solid)

# --- Step 7: Positioning ---
hollow_sector = (
    hollow_sector
    .translate(translate_vec)
    .rotate((0, 0, 0), (0, 0, 1), rotation_angle_deg)
)

# --- Export to STL ---
hollow_sector.val().exportStl("CoT.stl")
