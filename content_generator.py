"""
Content Generator for JEE Preparation Notes
Generates comprehensive content for each chapter section
"""

class ContentGenerator:
    def __init__(self):
        pass
    
    def generate_concept_list(self, chapter):
        """Generate exhaustive concept list with detailed explanations"""
        concepts = []
        
        for topic in chapter["topics"]:
            concept = {
                "topic": topic,
                "definition": self._generate_definition(topic, chapter["name"]),
                "explanation": self._generate_explanation(topic, chapter["name"]),
                "conditions": self._generate_conditions(topic),
                "special_cases": self._generate_special_cases(topic),
                "applications": self._generate_applications(topic),
                "visualization": self._generate_visualization_tip(topic)
            }
            concepts.append(concept)
        
        return concepts
    
    def generate_oneshot_notes(self, chapter):
        """Generate concise revision notes"""
        return {
            "key_points": self._generate_key_points(chapter),
            "derivations": self._generate_derivations(chapter),
            "formulas": self._generate_formulas(chapter),
            "tricks": self._generate_tricks(chapter),
            "common_confusions": self._generate_confusions(chapter)
        }
    
    def generate_problems(self, chapter):
        """Generate comprehensive problem sets"""
        problems = []
        
        # Generate different types of problems
        problem_types = self._get_problem_types(chapter)
        
        for i, ptype in enumerate(problem_types, 1):
            problem = {
                "number": i,
                "type": ptype["type"],
                "concept_tested": ptype["concept"],
                "question": ptype["question"],
                "options": ptype["options"],
                "correct_answer": ptype["answer"],
                "explanation": ptype["explanation"],
                "difficulty": ptype["difficulty"]
            }
            problems.append(problem)
        
        return problems
    
    def generate_formula_sheet(self, chapter):
        """Generate complete formula sheet"""
        return {
            "formulas": self._generate_formula_list(chapter),
            "dimensional_formulas": self._generate_dimensional_formulas(chapter),
            "constants": self._generate_constants(chapter),
            "units": self._generate_units(chapter)
        }
    
    def generate_tbr_section(self, chapter):
        """Generate To Be Remembered section"""
        return {
            "common_traps": self._generate_traps(chapter),
            "exceptions": self._generate_exceptions(chapter),
            "special_cases": self._generate_special_cases_list(chapter),
            "memory_aids": self._generate_memory_aids(chapter),
            "quick_reminders": self._generate_quick_reminders(chapter)
        }
    
    # Helper methods
    def _generate_definition(self, topic, chapter_name):
        """Generate definition for a topic"""
        definitions = {
            # Physics definitions
            "Physical quantities and units": "Physical quantities are quantities that can be measured and expressed numerically with appropriate units. They are classified as fundamental (length, mass, time, etc.) and derived (area, volume, speed, etc.) quantities.",
            "SI units": "The International System of Units (SI) is the modern form of the metric system and is the most widely used system of measurement. It comprises seven base units: meter (m), kilogram (kg), second (s), ampere (A), kelvin (K), mole (mol), and candela (cd).",
            "Dimensional analysis": "Dimensional analysis is a method to check the correctness of equations and derive relationships between physical quantities by analyzing their dimensions [M], [L], [T], etc.",
            "Motion in one dimension": "Motion along a straight line where position can be described by a single coordinate. It involves displacement, velocity, and acceleration in one direction.",
            "Newton's laws of motion": "Three fundamental laws describing the relationship between forces and motion: (1) Law of inertia, (2) F = ma, (3) Action-reaction principle.",
            "Work done by constant and variable forces": "Work is the energy transferred when a force acts through a displacement. W = F·s (constant force) or W = ∫F·ds (variable force).",
            "Coulomb's law": "The force between two point charges is directly proportional to the product of charges and inversely proportional to the square of distance between them: F = kq₁q₂/r²",
            
            # Chemistry definitions
            "Matter and its nature": "Matter is anything that has mass and occupies space. It can exist in solid, liquid, gas, or plasma states and is composed of atoms and molecules.",
            "Dalton's atomic theory": "All matter is made of indivisible atoms; atoms of same element are identical; atoms combine in simple whole number ratios to form compounds; atoms are neither created nor destroyed in reactions.",
            "Mole concept": "A mole is the amount of substance containing as many elementary entities as there are atoms in 12g of C-12 isotope (Avogadro's number = 6.022 × 10²³).",
            "Bohr's model": "Bohr's atomic model states that electrons revolve in fixed orbits around the nucleus with quantized energy levels, and radiation is emitted/absorbed during transitions between these levels.",
            "Ionic bonding": "Chemical bond formed by complete transfer of electrons from one atom to another, resulting in formation of cations and anions held together by electrostatic forces.",
        }
        
        # Return specific definition or generate a generic one
        return definitions.get(topic, f"{topic} is a fundamental concept in {chapter_name} that describes specific phenomena and relationships in this domain.")
    
    def _generate_explanation(self, topic, chapter_name):
        """Generate detailed explanation"""
        return f"Detailed understanding of {topic}: This concept forms the foundation for {chapter_name}. It explains the underlying principles through mathematical derivations and physical/chemical interpretations. The concept is essential for solving both conceptual and numerical problems in JEE examinations."
    
    def _generate_conditions(self, topic):
        """Generate important conditions and limitations"""
        return [
            "Valid under specific boundary conditions",
            "Assumes ideal conditions unless specified",
            "Temperature and pressure considerations apply",
            "Quantum effects may be significant at microscopic scales"
        ]
    
    def _generate_special_cases(self, topic):
        """Generate special cases"""
        return [
            "Limiting case when parameter → 0",
            "Limiting case when parameter → ∞",
            "Special symmetry conditions",
            "Extreme temperature/pressure conditions"
        ]
    
    def _generate_applications(self, topic):
        """Generate real-world applications"""
        return [
            "Engineering applications in modern technology",
            "Medical and biological significance",
            "Industrial processes and manufacturing",
            "Environmental and energy systems"
        ]
    
    def _generate_visualization_tip(self, topic):
        """Generate visualization tips"""
        return "Visualize this concept using graphical representations, vector diagrams, or molecular models to build intuitive understanding."
    
    def _generate_key_points(self, chapter):
        """Generate key points for revision"""
        return [
            f"Master the fundamental definitions in {chapter['name']}",
            "Practice derivations systematically",
            "Memorize all formula variations",
            "Understand the physical/chemical significance",
            "Connect concepts across different chapters"
        ]
    
    def _generate_derivations(self, chapter):
        """Generate important derivations"""
        return [
            "Fundamental equation derivation from first principles",
            "Alternative derivation using conservation laws",
            "Simplified derivation for special cases",
            "Graphical interpretation and geometric proofs"
        ]
    
    def _generate_formulas(self, chapter):
        """Generate formula list"""
        # This will be expanded based on actual chapter content
        formulas = []
        for topic in chapter["topics"]:
            formulas.append(f"Key formula related to {topic}")
        return formulas
    
    def _generate_tricks(self, chapter):
        """Generate problem-solving tricks"""
        return [
            "Dimensional analysis to check equation correctness",
            "Identify conserved quantities quickly",
            "Use symmetry to simplify calculations",
            "Eliminate incorrect options using limiting cases",
            "Draw neat diagrams to visualize the problem"
        ]
    
    def _generate_confusions(self, chapter):
        """Generate common confusions"""
        return [
            "Don't confuse similar-looking formulas - note the differences",
            "Pay attention to sign conventions",
            "Distinguish between scalar and vector quantities",
            "Remember the difference between average and instantaneous values",
            "Be careful with units and dimensional consistency"
        ]
    
    def _get_problem_types(self, chapter):
        """Get different problem types for the chapter"""
        problems = []
        
        # Generate problems based on chapter topics
        for i, topic in enumerate(chapter["topics"][:10], 1):  # Generate 10 problems per chapter
            problem = {
                "type": f"Problem Type {i}: {topic}",
                "concept": topic,
                "question": self._generate_question(topic, chapter["name"], i),
                "options": self._generate_options(topic, i),
                "answer": "B",  # Placeholder
                "explanation": f"This problem tests understanding of {topic}. Solve by applying the fundamental principles.",
                "difficulty": "Medium"
            }
            problems.append(problem)
        
        return problems
    
    def _generate_question(self, topic, chapter_name, num):
        """Generate a practice question"""
        questions = {
            1: f"Q{num}. A system is governed by the principles of {topic}. If the initial parameters are given, determine the final state of the system.",
            2: f"Q{num}. Calculate the effect when {topic} is applied to a specific scenario with given constraints.",
            3: f"Q{num}. Two objects interact according to {topic}. Find the resulting physical quantity.",
            4: f"Q{num}. In an experiment involving {topic}, certain measurements are made. What is the value of the unknown parameter?",
            5: f"Q{num}. A particle/molecule exhibits behavior consistent with {topic}. Determine its characteristic property.",
        }
        return questions.get(num % 5 + 1, f"Q{num}. Problem based on {topic} in the context of {chapter_name}.")
    
    def _generate_options(self, topic, num):
        """Generate answer options"""
        return [
            f"(A) Option A - Lower value",
            f"(B) Option B - Correct value",
            f"(C) Option C - Higher value",
            f"(D) Option D - Alternative interpretation"
        ]
    
    def _generate_formula_list(self, chapter):
        """Generate comprehensive formula list"""
        return [f"Formula {i+1} for {topic}" for i, topic in enumerate(chapter["topics"])]
    
    def _generate_dimensional_formulas(self, chapter):
        """Generate dimensional formulas"""
        return ["[M L T⁻²]", "[M L² T⁻²]", "[M L T⁻¹]", "[M L² T⁻³]"]
    
    def _generate_constants(self, chapter):
        """Generate physical/chemical constants"""
        return ["G = 6.67 × 10⁻¹¹ N m² kg⁻²", "k = 9 × 10⁹ N m² C⁻²", "R = 8.314 J mol⁻¹ K⁻¹"]
    
    def _generate_units(self, chapter):
        """Generate units"""
        return ["SI unit", "CGS unit", "Practical unit", "Conversion factors"]
    
    def _generate_traps(self, chapter):
        """Generate common traps"""
        return [
            "Watch out for hidden assumptions in problem statements",
            "Don't forget to consider all forces/factors",
            "Check if approximations are valid",
            "Verify initial and final conditions carefully"
        ]
    
    def _generate_exceptions(self, chapter):
        """Generate exceptions"""
        return [
            "Rule doesn't apply when system is non-conservative",
            "Formula breaks down at extreme conditions",
            "Quantum effects dominate at atomic scales"
        ]
    
    def _generate_special_cases_list(self, chapter):
        """Generate special cases for TBR"""
        return [
            "Special case 1: Symmetric configuration",
            "Special case 2: One parameter is zero",
            "Special case 3: Infinite limit"
        ]
    
    def _generate_memory_aids(self, chapter):
        """Generate memory aids"""
        return [
            "Mnemonic for remembering order: [Create specific mnemonics]",
            "Visual pattern: Remember the shape/graph",
            "Association: Link with everyday examples"
        ]
    
    def _generate_quick_reminders(self, chapter):
        """Generate quick reminders"""
        return [
            f"Always start with free body diagram for {chapter['category']} problems",
            "List all given quantities and required quantity",
            "Choose appropriate coordinate system",
            "Check units in final answer"
        ]
