"""
Comprehensive JEE Content Database
Real formulas, derivations, concepts, and problems for all chapters
"""

# PHYSICS CONTENT DATABASE
PHYSICS_CONTENT = {
    "physics_01": {  # Units and Measurements
        "formulas": [
            "[Force] = [M L T⁻²]",
            "[Energy] = [M L² T⁻²]",
            "[Power] = [M L² T⁻³]",
            "[Pressure] = [M L⁻¹ T⁻²]",
            "Percentage error = (Δx/x) × 100%",
            "Relative error = Δx/x",
            "1 light year = 9.46 × 10¹⁵ m",
            "1 parsec = 3.26 light years"
        ],
        "key_concepts": [
            "Dimensional analysis can check correctness but cannot determine dimensionless constants",
            "Principle of homogeneity: only terms with same dimensions can be added/subtracted",
            "Vernier callipers least count = 1 MSD - 1 VSD = 0.1 mm typically",
            "Screw gauge least count = Pitch/Number of divisions on circular scale",
            "Significant figures: all non-zero digits are significant; zeros between non-zero digits are significant"
        ],
        "important_derivations": [
            "Derivation of least count for vernier callipers",
            "Error propagation in addition and multiplication",
            "Dimensional analysis of physical equations"
        ]
    },
    
    "physics_02": {  # Kinematics
        "formulas": [
            "v = u + at",
            "s = ut + (1/2)at²",
            "v² = u² + 2as",
            "Average velocity = (Initial + Final velocity)/2 (for constant acceleration)",
            "Range = (u²sin2θ)/g",
            "Maximum height = (u²sin²θ)/(2g)",
            "Time of flight = (2usinθ)/g",
            "Centripetal acceleration = v²/r = ω²r",
            "Relative velocity: v₁₂ = v₁ - v₂"
        ],
        "key_concepts": [
            "Velocity is always tangent to the path at any instant",
            "Acceleration can be tangential and normal components",
            "For projectile motion, horizontal velocity remains constant",
            "At maximum height, vertical component of velocity becomes zero",
            "For maximum range, angle of projection = 45°",
            "Same range for complementary angles (θ and 90°-θ)"
        ],
        "important_derivations": [
            "Equations of motion from v-t graphs",
            "Trajectory equation: y = xtanθ - (gx²)/(2u²cos²θ)",
            "Relative velocity in 2D motion"
        ]
    },
    
    "physics_03": {  # Laws of Motion
        "formulas": [
            "F = ma (Newton's second law)",
            "F_friction = μN (limiting friction)",
            "F_s,max = μ_s N (static friction)",
            "F_k = μ_k N (kinetic friction)",
            "Centripetal force = mv²/r",
            "Tension in string constraint: if v₁ = 2v₂, then a₁ = 2a₂",
            "Pseudo force = ma (in opposite direction of acceleration)"
        ],
        "key_concepts": [
            "Newton's first law: A body continues in state of rest or uniform motion unless acted upon by external force",
            "Action and reaction act on different bodies, never cancel each other",
            "Friction is self-adjusting up to limiting value",
            "μ_static > μ_kinetic always",
            "In circular motion, net force towards center = mv²/r",
            "Pseudo forces appear only in non-inertial reference frames"
        ],
        "important_derivations": [
            "Motion on inclined plane with friction",
            "Banking of roads: tanθ = v²/(rg)",
            "Pulley system analysis using constraint equations"
        ]
    },
    
    "physics_04": {  # Work, Energy and Power
        "formulas": [
            "Work = F·s = Fscosθ",
            "Kinetic Energy = (1/2)mv²",
            "Work-Energy Theorem: W_net = ΔKE",
            "Gravitational PE = mgh (near earth)",
            "Elastic PE = (1/2)kx²",
            "Power = Work/time = F·v",
            "Coefficient of restitution e = (v₂-v₁)/(u₁-u₂)",
            "For elastic collision: e = 1, KE conserved",
            "For inelastic collision: 0 ≤ e < 1",
            "For perfectly inelastic: e = 0, bodies stick together"
        ],
        "key_concepts": [
            "Work done by conservative force is path independent",
            "Mechanical energy conserved when only conservative forces act",
            "Work done by friction is always negative",
            "In elastic collision, both momentum and KE are conserved",
            "In all collisions, momentum is always conserved",
            "Maximum transfer of KE when m₁ = m₂ in elastic collision"
        ],
        "important_derivations": [
            "Velocities after elastic collision: v₁ = ((m₁-m₂)u₁ + 2m₂u₂)/(m₁+m₂)",
            "Work-energy theorem proof",
            "Conservation of mechanical energy for conservative forces"
        ]
    },
    
    "physics_10": {  # Electrostatics
        "formulas": [
            "Coulomb's Law: F = kq₁q₂/r² where k = 9×10⁹ Nm²/C²",
            "Electric field: E = F/q = kQ/r²",
            "Electric potential: V = kQ/r",
            "Potential energy: U = kq₁q₂/r",
            "Electric field due to dipole (axial): E = 2kp/r³",
            "Electric field due to dipole (equatorial): E = kp/r³",
            "Gauss's Law: Φ = q_enclosed/ε₀",
            "Capacitance: C = Q/V",
            "Parallel plate capacitor: C = ε₀A/d",
            "With dielectric: C' = KC (K = dielectric constant)",
            "Energy stored: U = (1/2)CV² = (1/2)QV = Q²/(2C)",
            "Series: 1/C_eq = 1/C₁ + 1/C₂ + ...",
            "Parallel: C_eq = C₁ + C₂ + ..."
        ],
        "key_concepts": [
            "Electric field lines never cross each other",
            "Field lines always perpendicular to equipotential surface",
            "Inside a conductor, E = 0 and V = constant",
            "Charge always resides on outer surface of conductor",
            "Electrostatic shielding: inside hollow conductor is field-free",
            "Capacitance depends only on geometry, not on charge or voltage"
        ],
        "important_derivations": [
            "Electric field using Gauss's law for: sphere, cylinder, infinite sheet",
            "Capacitance of parallel plate capacitor",
            "Energy density in electric field: u = (1/2)ε₀E²"
        ]
    },
    
    "physics_11": {  # Current Electricity
        "formulas": [
            "I = Q/t (current)",
            "V = IR (Ohm's law)",
            "R = ρL/A (resistance)",
            "R_T = R₀(1 + αΔT) (temperature dependence)",
            "P = VI = I²R = V²/R (power)",
            "Series: R_eq = R₁ + R₂ + ...",
            "Parallel: 1/R_eq = 1/R₁ + 1/R₂ + ...",
            "Kirchhoff's current law: ΣI_in = ΣI_out",
            "Kirchhoff's voltage law: ΣV = 0 (in closed loop)",
            "Wheatstone bridge balance: P/Q = R/S",
            "Meter bridge: R/S = l/(100-l)",
            "EMF: ε = V + Ir (r = internal resistance)",
            "Drift velocity: v_d = I/(neA)"
        ],
        "key_concepts": [
            "Current flows from high to low potential",
            "Conventional current direction opposite to electron flow",
            "Resistivity is material property, resistance depends on geometry",
            "For conductors, resistance increases with temperature",
            "For semiconductors, resistance decreases with temperature",
            "Maximum power transfer when R_load = r (internal resistance)"
        ],
        "important_derivations": [
            "Relation between drift velocity and current",
            "Wheatstone bridge balanced condition",
            "Effective EMF and resistance for cells in series and parallel"
        ]
    }
}

# CHEMISTRY CONTENT DATABASE
CHEMISTRY_CONTENT = {
    "chemistry_01": {  # Basic Concepts
        "formulas": [
            "Number of moles n = mass/molar mass = N/Nₐ",
            "Nₐ = 6.022 × 10²³ (Avogadro's number)",
            "Molarity M = moles of solute/volume of solution (L)",
            "Molality m = moles of solute/mass of solvent (kg)",
            "Mole fraction χ = n_i/n_total",
            "Mass % = (mass of component/total mass) × 100",
            "Volume % = (volume of component/total volume) × 100",
            "ppm = (mass of component/total mass) × 10⁶",
            "Limiting reagent: reagent that is completely consumed",
            "% yield = (actual yield/theoretical yield) × 100"
        ],
        "key_concepts": [
            "Law of conservation of mass: mass is conserved in chemical reactions",
            "Law of definite proportions: compound has fixed composition by mass",
            "Law of multiple proportions: elements combine in simple whole number ratios",
            "Limiting reagent determines amount of product formed",
            "Empirical formula shows simplest ratio of atoms",
            "Molecular formula is multiple of empirical formula"
        ],
        "important_calculations": [
            "Finding empirical and molecular formulas from % composition",
            "Stoichiometry calculations using mole concept",
            "Limiting reagent and excess reagent calculations"
        ]
    },
    
    "chemistry_02": {  # Atomic Structure
        "formulas": [
            "E = hν = hc/λ (Planck's equation)",
            "λ = h/p (de Broglie wavelength)",
            "1/λ = R(1/n₁² - 1/n₂²) (Rydberg formula for hydrogen)",
            "R = 1.097 × 10⁷ m⁻¹ (Rydberg constant)",
            "E_n = -13.6/n² eV (energy levels of hydrogen)",
            "r_n = 0.529n² Å (Bohr radius)",
            "mvr = nh/2π (Bohr's quantization condition)",
            "ΔE = 13.6(1/n₁² - 1/n₂²) eV",
            "Heisenberg uncertainty: Δx·Δp ≥ h/4π"
        ],
        "key_concepts": [
            "Electrons have both particle and wave properties",
            "Energy is quantized in atoms",
            "Lyman series: UV region (n₁=1)",
            "Balmer series: Visible region (n₁=2)",
            "Paschen series: IR region (n₁=3)",
            "Quantum numbers: n (principal), l (azimuthal), m_l (magnetic), m_s (spin)",
            "Pauli exclusion: no two electrons can have all four quantum numbers same",
            "Aufbau: electrons fill lower energy levels first",
            "Hund's rule: maximum unpaired electrons in degenerate orbitals"
        ],
        "important_derivations": [
            "Energy of electron in nth orbit",
            "Radius of nth Bohr orbit",
            "Wavelength of spectral lines using Rydberg formula"
        ]
    },
    
    "chemistry_05": {  # Thermodynamics
        "formulas": [
            "ΔU = q + w (First law)",
            "w = -P_ext·ΔV (work done by gas)",
            "ΔH = ΔU + PΔV (enthalpy change)",
            "ΔH = nC_pΔT (at constant pressure)",
            "ΔU = nC_vΔT (at constant volume)",
            "C_p - C_v = R",
            "ΔH_reaction = ΣΔH_f(products) - ΣΔH_f(reactants) (Hess's law)",
            "ΔS = q_rev/T (entropy change)",
            "ΔG = ΔH - TΔS (Gibbs free energy)",
            "ΔG° = -RTlnK (equilibrium constant relation)",
            "For spontaneous process: ΔG < 0"
        ],
        "key_concepts": [
            "Internal energy is state function",
            "Heat and work are path functions",
            "Exothermic: ΔH < 0 (heat released)",
            "Endothermic: ΔH > 0 (heat absorbed)",
            "Entropy increases for spontaneous processes (ΔS_universe > 0)",
            "Standard state: 1 bar pressure, 25°C",
            "ΔH_f° of elements in standard state = 0",
            "Spontaneity: ΔG < 0 (spontaneous), ΔG > 0 (non-spontaneous), ΔG = 0 (equilibrium)"
        ],
        "important_derivations": [
            "Relation between ΔH and ΔU: ΔH = ΔU + ΔnRT",
            "Derivation of C_p - C_v = R",
            "Gibbs free energy and spontaneity"
        ]
    },
    
    "chemistry_06": {  # Chemical Equilibrium
        "formulas": [
            "K_c = [products]/[reactants] (concentration equilibrium constant)",
            "K_p = P(products)/P(reactants) (pressure equilibrium constant)",
            "K_p = K_c(RT)^Δn",
            "pH = -log[H⁺]",
            "pOH = -log[OH⁻]",
            "pH + pOH = 14 (at 25°C)",
            "K_w = [H⁺][OH⁻] = 10⁻¹⁴ (at 25°C)",
            "K_a = [H⁺][A⁻]/[HA] (acid dissociation)",
            "K_b = [OH⁻][HB⁺]/[B] (base dissociation)",
            "pK_a + pK_b = 14",
            "Henderson-Hasselbalch: pH = pK_a + log([A⁻]/[HA])",
            "K_sp = solubility product",
            "Ionic product > K_sp: precipitation occurs"
        ],
        "key_concepts": [
            "Le Chatelier's principle: system shifts to counteract stress",
            "Increasing temperature favors endothermic direction",
            "Increasing pressure favors side with fewer moles",
            "Adding inert gas at constant volume doesn't affect equilibrium",
            "Catalyst doesn't change K, only speeds up attainment of equilibrium",
            "Buffer solution resists pH change",
            "Common ion effect decreases solubility"
        ],
        "important_derivations": [
            "Relation between K_p and K_c",
            "Derivation of Henderson-Hasselbalch equation",
            "Solubility calculations using K_sp"
        ]
    }
}

# JEE-STYLE PROBLEMS DATABASE
JEE_PROBLEMS = {
    "physics_02": [  # Kinematics
        {
            "question": "A particle is projected with velocity u at angle θ with horizontal. The average velocity of the particle between the instants when it crosses the same level is:",
            "options": [
                "(A) u cosθ",
                "(B) u sinθ",
                "(C) u",
                "(D) u/2"
            ],
            "answer": "A",
            "explanation": "Average velocity = total displacement/total time. Horizontal displacement R in time T. Since vertical displacement is zero, average velocity = R/T = u cosθ (horizontal component remains constant)."
        },
        {
            "question": "Two projectiles are thrown simultaneously with same speed at angles 30° and 60° with horizontal. The ratio of their maximum heights is:",
            "options": [
                "(A) 1:2",
                "(B) 1:3",
                "(C) 2:3",
                "(D) 3:2"
            ],
            "answer": "B",
            "explanation": "H = u²sin²θ/(2g). H₁/H₂ = sin²30°/sin²60° = (1/2)²/(√3/2)² = (1/4)/(3/4) = 1/3"
        },
        {
            "question": "A stone is dropped from rest from a height h. The distance covered in the last second of its motion is 7/16 of the total height. Find h (take g=10 m/s²):",
            "options": [
                "(A) 80 m",
                "(B) 100 m",
                "(C) 120 m",
                "(D) 160 m"
            ],
            "answer": "A",
            "explanation": "Distance in nth second = u + g(n-½). Here u=0, distance = g(n-½) = 7h/16. Also h = ½gn². Solving: g(n-½) = 7×½gn²/16. Simplifying: n-½ = 7n²/16. n=4s. Therefore h = ½×10×16 = 80m."
        },
        {
            "question": "A car accelerates from rest with 2 m/s² for 10 s, then decelerates at 4 m/s² until it stops. Total distance covered is:",
            "options": [
                "(A) 100 m",
                "(B) 150 m",
                "(C) 200 m",
                "(D) 250 m"
            ],
            "answer": "B",
            "explanation": "Distance in acceleration: s₁ = ½at² = ½×2×100 = 100m. Final velocity v = at = 20m/s. Distance in deceleration: s₂ = v²/(2a) = 400/8 = 50m. Total = 150m."
        },
        {
            "question": "A body moves with velocity v₁ for time t₁ and v₂ for time t₂ in the same direction. Average velocity is:",
            "options": [
                "(A) (v₁+v₂)/2",
                "(B) (v₁t₁+v₂t₂)/(t₁+t₂)",
                "(C) √(v₁v₂)",
                "(D) 2v₁v₂/(v₁+v₂)"
            ],
            "answer": "B",
            "explanation": "Average velocity = total displacement/total time = (v₁t₁+v₂t₂)/(t₁+t₂)."
        },
        {
            "question": "For a projectile, the ratio of maximum height to range is 1:4. The angle of projection is:",
            "options": [
                "(A) 30°",
                "(B) 45°",
                "(C) 53°",
                "(D) 60°"
            ],
            "answer": "B",
            "explanation": "H/R = ¼. (u²sin²θ/2g)/(u²sin2θ/g) = ¼. tanθ/4 = ¼. tanθ = 1. θ = 45°."
        },
        {
            "question": "A particle starts from rest with acceleration a = (4-2t) m/s². Velocity at t=2s is:",
            "options": [
                "(A) 0 m/s",
                "(B) 2 m/s",
                "(C) 4 m/s",
                "(D) 8 m/s"
            ],
            "answer": "C",
            "explanation": "v = ∫a dt = ∫(4-2t)dt = 4t - t². At t=2: v = 8-4 = 4 m/s."
        },
        {
            "question": "Two trains approaching each other at 20 m/s and 30 m/s. When separation is 500m, a bird flies from first train to second at 50 m/s. After touching second train, it returns to first. Distance covered by bird when trains meet:",
            "options": [
                "(A) 250 m",
                "(B) 500 m",
                "(C) 750 m",
                "(D) 1000 m"
            ],
            "answer": "B",
            "explanation": "Time for trains to meet = 500/(20+30) = 10s. In this time, bird flies at 50 m/s. Distance = 50×10 = 500m."
        }
    ],
    
    "physics_10": [  # Electrostatics
        {
            "question": "Two point charges +8μC and -2μC are placed 12 cm apart. At what point on the line joining them will the electric field be zero?",
            "options": [
                "(A) 8 cm from +8μC",
                "(B) 4 cm from -2μC",
                "(C) 6 cm from +8μC",
                "(D) At the midpoint"
            ],
            "answer": "A",
            "explanation": "Field is zero where E₁ = E₂. Let point be at distance x from +8μC. Then: k(8)/x² = k(2)/(12-x)². Solving: 8(12-x)² = 2x². Taking square root: 2√2(12-x) = x√2. x = 8 cm."
        },
        {
            "question": "A parallel plate capacitor with air has capacitance C. If half the space between plates is filled with dielectric constant K=4, the new capacitance is:",
            "options": [
                "(A) 2C",
                "(B) 4C/3",
                "(C) 8C/5",
                "(D) 5C/4"
            ],
            "answer": "C",
            "explanation": "Two capacitors in series: C₁ = ε₀A/(d/2) = 2C (air half), C₂ = Kε₀A/(d/2) = 8C (dielectric half). Series: 1/C_eq = 1/2C + 1/8C = 5/8C. Therefore C_eq = 8C/5."
        },
        {
            "question": "Electric field inside a uniformly charged spherical shell is:",
            "options": [
                "(A) kQ/r²",
                "(B) kQ/R²",
                "(C) Zero",
                "(D) Infinite"
            ],
            "answer": "C",
            "explanation": "By Gauss's law, enclosed charge inside the shell is zero, so electric field inside = 0."
        },
        {
            "question": "Three capacitors 2μF, 3μF, and 6μF are connected in series. Equivalent capacitance is:",
            "options": [
                "(A) 1 μF",
                "(B) 2 μF",
                "(C) 3 μF",
                "(D) 11 μF"
            ],
            "answer": "A",
            "explanation": "1/C = 1/2 + 1/3 + 1/6 = 3/6 + 2/6 + 1/6 = 6/6 = 1. Therefore C = 1 μF."
        },
        {
            "question": "Work done in carrying a charge Q from point A to point B in an electric field is W. The potential difference V_B - V_A is:",
            "options": [
                "(A) W/Q",
                "(B) -W/Q",
                "(C) WQ",
                "(D) Q/W"
            ],
            "answer": "B",
            "explanation": "Work by external force = -Work by electric field. W_ext = Q(V_B - V_A). Given W = W_ext, so V_B - V_A = W/Q. But conventionally, work against field gives negative sign, so V_B - V_A = -W/Q."
        },
        {
            "question": "Energy stored in a capacitor of capacitance 5μF charged to 100V is:",
            "options": [
                "(A) 0.025 J",
                "(B) 0.25 J",
                "(C) 2.5 J",
                "(D) 25 J"
            ],
            "answer": "A",
            "explanation": "U = ½CV² = ½×5×10⁻⁶×(100)² = ½×5×10⁻⁶×10⁴ = 0.025 J."
        },
        {
            "question": "A charge Q is divided into two parts q and (Q-q). The two parts are placed at a fixed distance. For maximum force between them, q should be:",
            "options": [
                "(A) Q/4",
                "(B) Q/3",
                "(C) Q/2",
                "(D) 3Q/4"
            ],
            "answer": "C",
            "explanation": "F = kq(Q-q)/r². For max F, dF/dq = 0. k(Q-2q)/r² = 0. Therefore q = Q/2."
        },
        {
            "question": "The electric potential at the center of a uniformly charged ring of charge Q and radius R is:",
            "options": [
                "(A) Zero",
                "(B) kQ/R",
                "(C) kQ/R²",
                "(D) kQ/2R"
            ],
            "answer": "B",
            "explanation": "All points on the ring are equidistant from center. V = kQ/R."
        }
    ],
    
    "chemistry_06": [  # Equilibrium
        {
            "question": "For the reaction N₂ + 3H₂ ⇌ 2NH₃, K_c = 0.5. If K_p is 4.28 × 10⁻⁵ at 400K, find the value of R:",
            "options": [
                "(A) 0.082",
                "(B) 8.314",
                "(C) 0.0821",
                "(D) 2"
            ],
            "answer": "C",
            "explanation": "K_p = K_c(RT)^Δn. Δn = 2-4 = -2. 4.28×10⁻⁵ = 0.5(R×400)⁻². Solving: (R×400)² = 0.5/(4.28×10⁻⁵). R ≈ 0.0821 L atm K⁻¹ mol⁻¹."
        }
    ]
}

def get_chapter_formulas(chapter_id):
    """Get formulas for a specific chapter"""
    if chapter_id in PHYSICS_CONTENT:
        return PHYSICS_CONTENT[chapter_id].get("formulas", [])
    elif chapter_id in CHEMISTRY_CONTENT:
        return CHEMISTRY_CONTENT[chapter_id].get("formulas", [])
    return []

def get_chapter_concepts(chapter_id):
    """Get key concepts for a specific chapter"""
    if chapter_id in PHYSICS_CONTENT:
        return PHYSICS_CONTENT[chapter_id].get("key_concepts", [])
    elif chapter_id in CHEMISTRY_CONTENT:
        return CHEMISTRY_CONTENT[chapter_id].get("key_concepts", [])
    return []

def get_chapter_problems(chapter_id):
    """Get problems for a specific chapter"""
    return JEE_PROBLEMS.get(chapter_id, [])
