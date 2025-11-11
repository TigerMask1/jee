# JEE Preparation PDF Generator

Complete Physics and Chemistry notes generator for JEE Main + Advanced preparation.

## Features

- **46 Complete Chapters**: 21 Physics + 25 Chemistry chapters
- **Comprehensive Content**: Concepts, revision notes, problems, formulas, and TBR sections
- **Professional PDFs**: High-quality, printable format with proper typography
- **Batch Generation**: Generate all PDFs automatically

## Structure

Each chapter PDF contains:
1. **Concepts and Theory List** - Exhaustive explanations with definitions, conditions, and applications
2. **One-Shot Revision Notes** - Concise notes with all formulas, derivations, and tricks
3. **Practice Problems** - Multiple problem types with detailed solutions
4. **Formula Sheet** - Complete formulas with dimensional analysis
5. **TBR Section** - Common traps, exceptions, and memory aids
6. **Answer Key** - Complete solutions with explanations

## Usage

Run the PDF generator:
```bash
python generate_pdfs.py
```

All PDFs will be saved in the `output/` folder:
- `output/Physics/` - All physics chapter PDFs
- `output/Chemistry/` - All chemistry chapter PDFs
- `output/Index/` - Index files for both subjects

## Chapter Coverage

### Physics (21 Chapters)
- Mechanics: Units, Kinematics, Laws of Motion, Work-Energy, Rotation, Gravitation, Fluids, SHM
- Thermodynamics: Heat and Thermodynamics
- Electromagnetism: Electrostatics, Current, Magnetism, Induction, AC, EM Waves
- Optics: Ray Optics, Wave Optics
- Modern Physics: Dual Nature, Atoms & Nuclei, Semiconductors

### Chemistry (25 Chapters)
- Physical Chemistry: Basic Concepts, Atomic Structure, Bonding, States of Matter, Thermodynamics, Equilibrium, Redox, Kinetics, Solutions, Surface Chemistry
- Inorganic Chemistry: Periodic Table, Hydrogen, s-Block, p-Block, d-f Block, Coordination, Environmental
- Organic Chemistry: Basic Principles, Hydrocarbons, Halogens, Oxygen Compounds, Nitrogen Compounds, Polymers, Biomolecules, Everyday Chemistry

## Output

Total PDFs generated: **48 files**
- 21 Physics chapters
- 25 Chemistry chapters  
- 2 Index files

## Requirements

- Python 3.11+
- reportlab
- fpdf2
- pypdf
