"""
Comprehensive JEE Physics and Chemistry Chapter Definitions
"""

PHYSICS_CHAPTERS = [
    # MECHANICS
    {
        "id": "physics_01",
        "name": "Units, Dimensions and Measurements",
        "category": "Mechanics",
        "topics": [
            "Physical quantities and units", "SI units", "Dimensional analysis",
            "Dimensional formulae and equations", "Error analysis",
            "Significant figures", "Vernier callipers and screw gauge"
        ]
    },
    {
        "id": "physics_02",
        "name": "Kinematics",
        "category": "Mechanics",
        "topics": [
            "Motion in one dimension", "Motion in two dimensions",
            "Relative velocity", "Projectile motion", "Circular motion",
            "Uniform and non-uniform motion", "Instantaneous velocity and acceleration"
        ]
    },
    {
        "id": "physics_03",
        "name": "Laws of Motion",
        "category": "Mechanics",
        "topics": [
            "Newton's laws of motion", "Free body diagrams", "Friction",
            "Circular motion dynamics", "Pseudo forces", "String constraint problems",
            "Wedge and block systems", "Pulley systems"
        ]
    },
    {
        "id": "physics_04",
        "name": "Work, Energy and Power",
        "category": "Mechanics",
        "topics": [
            "Work done by constant and variable forces", "Kinetic energy theorem",
            "Potential energy", "Conservative and non-conservative forces",
            "Power", "Collisions", "Center of mass"
        ]
    },
    {
        "id": "physics_05",
        "name": "Rotational Motion",
        "category": "Mechanics",
        "topics": [
            "Rigid body motion", "Moment of inertia", "Torque",
            "Angular momentum", "Rolling motion", "Rotational kinetic energy",
            "Parallel and perpendicular axis theorems"
        ]
    },
    {
        "id": "physics_06",
        "name": "Gravitation",
        "category": "Mechanics",
        "topics": [
            "Newton's law of gravitation", "Gravitational potential and field",
            "Escape velocity", "Orbital velocity", "Satellites",
            "Kepler's laws", "Gravitational potential energy"
        ]
    },
    {
        "id": "physics_07",
        "name": "Properties of Solids and Fluids",
        "category": "Mechanics",
        "topics": [
            "Elasticity", "Stress and strain", "Hooke's law",
            "Young's modulus", "Bulk modulus", "Shear modulus",
            "Fluid pressure", "Pascal's law", "Archimedes principle",
            "Bernoulli's theorem", "Viscosity", "Surface tension"
        ]
    },
    {
        "id": "physics_08",
        "name": "Simple Harmonic Motion",
        "category": "Mechanics",
        "topics": [
            "Simple harmonic motion", "Spring mass systems",
            "Pendulum", "Energy in SHM", "Damped oscillations",
            "Forced oscillations and resonance"
        ]
    },
    
    # THERMODYNAMICS
    {
        "id": "physics_09",
        "name": "Heat and Thermodynamics",
        "category": "Thermodynamics",
        "topics": [
            "Temperature and heat", "Thermal expansion", "Calorimetry",
            "Heat transfer mechanisms", "First law of thermodynamics",
            "Thermodynamic processes", "Second law of thermodynamics",
            "Carnot engine", "Entropy", "Kinetic theory of gases"
        ]
    },
    
    # ELECTROMAGNETISM
    {
        "id": "physics_10",
        "name": "Electrostatics",
        "category": "Electromagnetism",
        "topics": [
            "Coulomb's law", "Electric field and potential",
            "Gauss's law", "Capacitance", "Dielectrics",
            "Energy stored in capacitors", "Capacitor combinations"
        ]
    },
    {
        "id": "physics_11",
        "name": "Current Electricity",
        "category": "Electromagnetism",
        "topics": [
            "Electric current", "Ohm's law", "Resistance and resistivity",
            "Kirchhoff's laws", "Wheatstone bridge", "Meter bridge",
            "Potentiometer", "RC circuits", "Cells and EMF"
        ]
    },
    {
        "id": "physics_12",
        "name": "Magnetic Effects of Current",
        "category": "Electromagnetism",
        "topics": [
            "Biot-Savart law", "Ampere's law", "Magnetic field",
            "Force on current-carrying conductor", "Torque on current loop",
            "Moving coil galvanometer", "Ammeter and voltmeter"
        ]
    },
    {
        "id": "physics_13",
        "name": "Magnetism and Matter",
        "category": "Electromagnetism",
        "topics": [
            "Bar magnet", "Magnetic field lines", "Earth's magnetism",
            "Magnetic properties of materials", "Para, dia and ferromagnetism",
            "Magnetic susceptibility and permeability"
        ]
    },
    {
        "id": "physics_14",
        "name": "Electromagnetic Induction",
        "category": "Electromagnetism",
        "topics": [
            "Faraday's law", "Lenz's law", "Motional EMF",
            "Self and mutual inductance", "AC generator",
            "Transformer", "Eddy currents"
        ]
    },
    {
        "id": "physics_15",
        "name": "Alternating Current",
        "category": "Electromagnetism",
        "topics": [
            "AC voltage and current", "RMS and peak values",
            "Phasor diagrams", "LCR circuits", "Resonance",
            "Power in AC circuits", "LC oscillations"
        ]
    },
    {
        "id": "physics_16",
        "name": "Electromagnetic Waves",
        "category": "Electromagnetism",
        "topics": [
            "Displacement current", "Maxwell's equations",
            "Electromagnetic spectrum", "Properties of EM waves"
        ]
    },
    
    # OPTICS
    {
        "id": "physics_17",
        "name": "Ray Optics",
        "category": "Optics",
        "topics": [
            "Reflection and refraction", "Snell's law", "Total internal reflection",
            "Mirrors and lenses", "Lens formula", "Magnification",
            "Lens combination", "Prism", "Optical instruments"
        ]
    },
    {
        "id": "physics_18",
        "name": "Wave Optics",
        "category": "Optics",
        "topics": [
            "Huygens principle", "Interference", "Young's double slit",
            "Diffraction", "Polarization", "Brewster's law",
            "Malus law", "Coherent sources"
        ]
    },
    
    # MODERN PHYSICS
    {
        "id": "physics_19",
        "name": "Dual Nature of Matter and Radiation",
        "category": "Modern Physics",
        "topics": [
            "Photoelectric effect", "Einstein's photoelectric equation",
            "Matter waves", "de Broglie wavelength", "Davisson-Germer experiment"
        ]
    },
    {
        "id": "physics_20",
        "name": "Atoms and Nuclei",
        "category": "Modern Physics",
        "topics": [
            "Atomic models", "Bohr's model", "Hydrogen spectrum",
            "Nuclear structure", "Radioactivity", "Nuclear reactions",
            "Mass defect", "Binding energy", "Fission and fusion"
        ]
    },
    {
        "id": "physics_21",
        "name": "Semiconductor Electronics",
        "category": "Modern Physics",
        "topics": [
            "Energy bands", "PN junction", "Diode characteristics",
            "Rectifiers", "Zener diode", "Transistor",
            "Logic gates", "LED and solar cells"
        ]
    }
]

CHEMISTRY_CHAPTERS = [
    # PHYSICAL CHEMISTRY
    {
        "id": "chemistry_01",
        "name": "Some Basic Concepts of Chemistry",
        "category": "Physical Chemistry",
        "topics": [
            "Matter and its nature", "Dalton's atomic theory", "Mole concept",
            "Stoichiometry", "Empirical and molecular formulas",
            "Concentration terms", "Limiting reagent", "Percentage yield"
        ]
    },
    {
        "id": "chemistry_02",
        "name": "Atomic Structure",
        "category": "Physical Chemistry",
        "topics": [
            "Thomson and Rutherford models", "Bohr's model", "Quantum numbers",
            "Orbitals and their shapes", "Electronic configuration",
            "Aufbau principle", "Pauli exclusion", "Hund's rule"
        ]
    },
    {
        "id": "chemistry_03",
        "name": "Chemical Bonding and Molecular Structure",
        "category": "Physical Chemistry",
        "topics": [
            "Ionic bonding", "Covalent bonding", "Lewis structures",
            "VSEPR theory", "Hybridization", "Molecular orbital theory",
            "Hydrogen bonding", "Dipole moment"
        ]
    },
    {
        "id": "chemistry_04",
        "name": "States of Matter",
        "category": "Physical Chemistry",
        "topics": [
            "Gas laws", "Ideal gas equation", "Kinetic theory of gases",
            "Real gases", "van der Waals equation", "Liquid state",
            "Vapour pressure", "Solid state", "Crystal lattices"
        ]
    },
    {
        "id": "chemistry_05",
        "name": "Thermodynamics",
        "category": "Physical Chemistry",
        "topics": [
            "System and surroundings", "Internal energy", "Enthalpy",
            "Heat capacity", "Thermochemistry", "Hess's law",
            "Entropy", "Gibbs free energy", "Spontaneity"
        ]
    },
    {
        "id": "chemistry_06",
        "name": "Chemical Equilibrium",
        "category": "Physical Chemistry",
        "topics": [
            "Equilibrium constant", "Le Chatelier's principle",
            "Kp and Kc relationship", "Equilibrium in gaseous systems",
            "Ionic equilibrium", "pH and pOH", "Buffer solutions",
            "Solubility product", "Common ion effect"
        ]
    },
    {
        "id": "chemistry_07",
        "name": "Redox Reactions and Electrochemistry",
        "category": "Physical Chemistry",
        "topics": [
            "Oxidation and reduction", "Balancing redox reactions",
            "Electrochemical cells", "Nernst equation", "Conductance",
            "Kohlrausch's law", "Electrolysis", "Batteries and fuel cells"
        ]
    },
    {
        "id": "chemistry_08",
        "name": "Chemical Kinetics",
        "category": "Physical Chemistry",
        "topics": [
            "Rate of reaction", "Rate law", "Order of reaction",
            "Integrated rate equations", "Half-life", "Collision theory",
            "Activation energy", "Arrhenius equation", "Catalysis"
        ]
    },
    {
        "id": "chemistry_09",
        "name": "Solutions",
        "category": "Physical Chemistry",
        "topics": [
            "Types of solutions", "Concentration terms", "Raoult's law",
            "Colligative properties", "Osmotic pressure", "Elevation in boiling point",
            "Depression in freezing point", "Abnormal molar mass"
        ]
    },
    {
        "id": "chemistry_10",
        "name": "Surface Chemistry",
        "category": "Physical Chemistry",
        "topics": [
            "Adsorption", "Catalysis", "Colloids", "Emulsions",
            "Micelles", "Tyndall effect", "Brownian motion", "Coagulation"
        ]
    },
    
    # INORGANIC CHEMISTRY
    {
        "id": "chemistry_11",
        "name": "Classification of Elements and Periodicity",
        "category": "Inorganic Chemistry",
        "topics": [
            "Modern periodic law", "Periodic table", "Periodic trends",
            "Atomic radius", "Ionization energy", "Electron affinity",
            "Electronegativity", "Valency"
        ]
    },
    {
        "id": "chemistry_12",
        "name": "Hydrogen",
        "category": "Inorganic Chemistry",
        "topics": [
            "Position of hydrogen", "Isotopes", "Preparation and properties",
            "Hydrides", "Water", "Hydrogen peroxide", "Heavy water"
        ]
    },
    {
        "id": "chemistry_13",
        "name": "s-Block Elements",
        "category": "Inorganic Chemistry",
        "topics": [
            "Group 1 elements - alkali metals", "Group 2 elements - alkaline earth metals",
            "General properties", "Anomalous behaviour", "Important compounds",
            "Biological importance", "Uses"
        ]
    },
    {
        "id": "chemistry_14",
        "name": "p-Block Elements",
        "category": "Inorganic Chemistry",
        "topics": [
            "Group 13-18 elements", "General trends", "Inert pair effect",
            "Allotropes", "Oxides and halides", "Acids and bases",
            "Noble gases", "Interhalogen compounds"
        ]
    },
    {
        "id": "chemistry_15",
        "name": "d and f Block Elements",
        "category": "Inorganic Chemistry",
        "topics": [
            "Transition elements", "Electronic configuration", "Oxidation states",
            "Magnetic properties", "Colored ions", "Complex formation",
            "Interstitial compounds", "Lanthanoids and actinoids"
        ]
    },
    {
        "id": "chemistry_16",
        "name": "Coordination Compounds",
        "category": "Inorganic Chemistry",
        "topics": [
            "Werner's theory", "IUPAC nomenclature", "Isomerism",
            "Valence bond theory", "Crystal field theory", "Magnetic properties",
            "Color", "Bonding in coordination compounds"
        ]
    },
    {
        "id": "chemistry_17",
        "name": "Environmental Chemistry",
        "category": "Inorganic Chemistry",
        "topics": [
            "Air pollution", "Water pollution", "Soil pollution",
            "Green chemistry", "Greenhouse effect", "Ozone layer"
        ]
    },
    
    # ORGANIC CHEMISTRY
    {
        "id": "chemistry_18",
        "name": "Basic Principles of Organic Chemistry",
        "category": "Organic Chemistry",
        "topics": [
            "Classification of organic compounds", "Nomenclature",
            "Isomerism", "Electronic effects", "Inductive effect",
            "Resonance", "Hyperconjugation", "Electromeric effect"
        ]
    },
    {
        "id": "chemistry_19",
        "name": "Hydrocarbons",
        "category": "Organic Chemistry",
        "topics": [
            "Alkanes", "Alkenes", "Alkynes", "Aromatic hydrocarbons",
            "Preparation methods", "Physical properties", "Chemical reactions",
            "Electrophilic substitution", "Addition reactions"
        ]
    },
    {
        "id": "chemistry_20",
        "name": "Organic Compounds Containing Halogens",
        "category": "Organic Chemistry",
        "topics": [
            "Haloalkanes", "Haloarenes", "Nomenclature", "Preparation",
            "Nucleophilic substitution", "Elimination reactions",
            "Uses of haloalkanes"
        ]
    },
    {
        "id": "chemistry_21",
        "name": "Organic Compounds Containing Oxygen",
        "category": "Organic Chemistry",
        "topics": [
            "Alcohols", "Phenols", "Ethers", "Aldehydes", "Ketones",
            "Carboxylic acids", "Preparation and properties",
            "Reactions and mechanisms", "Important named reactions"
        ]
    },
    {
        "id": "chemistry_22",
        "name": "Organic Compounds Containing Nitrogen",
        "category": "Organic Chemistry",
        "topics": [
            "Amines", "Diazonium salts", "Cyanides and isocyanides",
            "Preparation", "Basicity", "Chemical reactions",
            "Distinction tests"
        ]
    },
    {
        "id": "chemistry_23",
        "name": "Polymers",
        "category": "Organic Chemistry",
        "topics": [
            "Classification of polymers", "Addition polymerization",
            "Condensation polymerization", "Natural polymers",
            "Synthetic polymers", "Biodegradable polymers"
        ]
    },
    {
        "id": "chemistry_24",
        "name": "Biomolecules",
        "category": "Organic Chemistry",
        "topics": [
            "Carbohydrates", "Proteins", "Nucleic acids", "Vitamins",
            "Enzymes", "Hormones", "Structure and functions"
        ]
    },
    {
        "id": "chemistry_25",
        "name": "Chemistry in Everyday Life",
        "category": "Organic Chemistry",
        "topics": [
            "Drugs and their classification", "Antibiotics", "Analgesics",
            "Tranquilizers", "Antiseptics", "Disinfectants",
            "Chemicals in food", "Cleansing agents"
        ]
    }
]

def get_all_chapters():
    """Return all chapters for both Physics and Chemistry"""
    return {
        "Physics": PHYSICS_CHAPTERS,
        "Chemistry": CHEMISTRY_CHAPTERS
    }

def get_chapter_count():
    """Get total chapter count"""
    return {
        "Physics": len(PHYSICS_CHAPTERS),
        "Chemistry": len(CHEMISTRY_CHAPTERS),
        "Total": len(PHYSICS_CHAPTERS) + len(CHEMISTRY_CHAPTERS)
    }
