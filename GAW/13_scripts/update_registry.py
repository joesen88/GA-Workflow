#!/usr/bin/env python3
import glob
import os
import re

PURPOSES = {
    # S01_ArithKernel
    "intPow": "Ganzzahlige Potenzierung b^n (Basis für alle Skalen- und Dämpfungsschranken)",
    "intPow_pos": "Beweist strikte Positivität b^n > 0 für b > 0",
    "intPow_add": "Exponentengesetz b^(m+n) = b^m * b^n",
    "sq_nonneg": "Nicht-Negativität jedes ganzen Quadrats x^2 >= 0",
    "sum4_sq_gap": "Strikte Vier-Quadrate-Lücke >= 1 abseits von (0,0,0,0) (Grundlage für Massen- & Energielücken)",
    "stepConserve": "Exakter divmod-Erhaltungsschritt (out, rem) = ((amount + carry)/D, %D)",
    "stepConserve_exact": "Erhaltungssatz D * out + rem = amount + carry",
    "normalizeTowerAux": "Rekursive Mehrstufen-Turmnormalisierung mit Übertragsmitführung",
    "normalizeTower": "Normalisiert eine beliebig tiefe Skalenliste zur Basis B",
    "evalTower": "Wertet eine Basis-B-Turmdarstellung exakt als Int aus",
    "tower_normalization_aux_exact": "Invarianzbeweis für normalizeTowerAux mit beliebigem Start-Carry",
    "tower_normalization_exact": "Hauptsatz: Turm-Normalisierung erhält den Gesamtwert exakt",
    "bit_capacity_bound": "Injektive Informationsschranke 2^n <= 2^b -> n = 2",
    "checkDivisors": "Konstruktiver Probedivisionstest bis sqrt(n)",
    "isPrimeTrial": "Entscheidbarer Primzahltest auf Nat (Single Source of Truth)",
    "IsSafePrimeStep": "Prädikat für sichere Primzahlstufen p = 2q + 1 (beide prim)",
    "safe_prime_chain_canon": "Verifiziert Safe-Prime-Kette 2->5->11->23->47 sowie 1013->2027",
    "safe_prime_coprime_step": "Teilerfremdheit gcd(2q+1, q) = 1 zweier Safe-Prime-Stufen",
    "fib": "Kanonische Fibonacci-Folge (0, 1, 1, 2, 3, 5, 8, 13, ...)",
    "gcd_add_left_id": "Euklid-Reduktionslemma gcd(a + b, a) = gcd(a, b)",
    "fib_coprime_succ": "Paarweise Teilerfremdheit gcd(F_n, F_{n+1}) = 1 für alle n",
    "fib_triple_coprime_and_sum": "Jedes Fibonacci-Tripel (F_n, F_{n+1}, F_{n+2}) ist paarweise teilerfremd mit F_{n+2} = F_n + F_{n+1}",
    "fibSum": "Summiert Fibonacci-Zahlen zu einer gegebenen Indexliste",
    "IsValidZeckendorf": "Gültigkeitsprädikat für Zeckendorf-Darstellungen (streng fallend, Abstand >= 2, keine Nachbarn)",
    "zeckendorfAux": "Konstruktiver Greedy-Zerleger ab Maximalindex k nach unten",
    "fib_mono": "Monotonie der Fibonacci-Folge a <= b -> fib a <= fib b",
    "fib_succ_pos": "Positivität fib (k + 1) >= 1 für alle k",
    "fib_le_bound_idx": "Wachstumsschranke n <= fib (n + 1)",
    "zeckendorfAux_all": "Korrektheitsinvariante des Greedy-Zerlegers unterhalb von fib (k + 1)",
    "zeckendorfDecompose": "Berechnet die kanonische Zeckendorf-Indexliste einer natürlichen Zahl n",
    "zeckendorfDecompose_exact_and_valid": "Hauptsatz (Satz von Zeckendorf): Exakte Summe = n und Nachbarfreiheit",
    # S05_NDimSpacesAndAxiom0
    "ComplexTripleCoord": "Komplexe Koordinate aus zwei selbstprüfenden Triple-Zahlen (Z[1/10, 1/13, 1/23])",
    "AnchorVec": "Beliebig-dimensionaler komplexer Anker-Vektor (List ComplexTripleCoord)",
    "rot90Coord": "Globale 90-Grad-Phasendrehung (Z_4-Generator i) einer Triple-Koordinate",
    "rot90TripleVec": "Globale 90-Grad-Phasendrehung eines n-dimensionalen Anker-Vektors",
    "tripleVecNormSq": "Quadratische Mantissen-Norm eines n-dimensionalen Anker-Vektors",
    "shiftTripleVec": "Globale Raum-Verschiebung eines n-dimensionalen Anker-Vektors um Beobachter-Drift",
    "tripleRelDistSq": "Koordinatenfreie Relativ-Distanz zweier n-dimensionaler Anker-Vektoren",
    "rot90Coord_four_eq_id": "Vierfache 90-Grad-Drehung ergibt exakt die Identität",
    "rot90TripleVec_four_eq_id": "Globale Z_4-Zyklizität auf beliebigen Dimensionen n",
    "tripleVecNormSq_rot90_invariant": "Globale Phasendrehinvarianz der quadratischen Norm in n Dimensionen",
    "addTriple_same_exp_mant": "Mantissen-Additivität bei übereinstimmenden Triple-Exponenten",
    "tripleRelDistSq_shift_invariant": "Axiom 0: Koordinatenfreie Verschiebungsinvarianz der Relativ-Distanz",
    "scale_nullspace_nontrivial": "Case-II-Obstruktion: Wertgleiche Triple-Zahlen mit unterschiedlichen Roh-Mantissen",
    # S06_QuaternionsAndGauge4m
    "LipQuat": "Ganzzahlige Lipschitz-Quaternion (w + xi + yj + zk)",
    "mulQuat": "Nicht-abelsches Hamilton-Quaternionenprodukt auf Int",
    "conjQuat": "Quaternionen-Konjugation (w - xi - yj - zk)",
    "subQuat": "Komponentenweise Subtraktion zweier Quaternionen",
    "quatNormSq": "Quadratische Norm w^2 + x^2 + y^2 + z^2 einer Lipschitz-Quaternion",
    "quatPlaquetteDefect": "Nicht-abelscher Plaquette-Kommutator p*q - q*p",
    "plaquetteMassGap": "Plaquette-Energie/Massenlücke ||p*q - q*p||^2",
    "gaugeAnchors": "Linksmultiplikative Eichwirkung auf beliebige 4m-Ankerlisten",
    "chainGaugeAnchors": "Hintereinanderschaltung einer beliebigen Eichkette gs auf 4m-Anker",
    "totalAnchorNormSq": "Gesamtes 4m-Normquadrat einer Ankerliste",
    "chainNormProd": "Normprodukt einer Quaternionen-Eichkette",
    "unitLipQuats": "Die 8 kanonischen S^3-Einheits-Lipschitz-Quaternionen (±1, ±i, ±j, ±k)",
    "quatNormSq_nonneg": "Nicht-Negativität der Quaternionen-Norm",
    "quatNormSq_conj": "Norminvarianz unter Quaternionen-Konjugation",
    "euler_four_squares": "Allgemeine Eulersche Vier-Quadrate-Identität ||p*q||^2 = ||p||^2 * ||q||^2",
    "gaugeAnchors_scales_norm": "Skalierungsgesetz der 4m-Ankernorm unter einer Eichtransformation",
    "chainGaugeAnchors_scales_norm": "Skalierungsgesetz unter beliebigen Eichketten gs",
    "unitLipQuats_all_norm_one": "Alle 8 kanonischen S^3-Einheitsquaternionen haben Normquadrat 1",
    "unit_chainGaugeAnchors_invariant": "Exakte 4m-Norminvarianz unter beliebigen unitären S^3-Eichketten",
    "nonabelian_plaquette_mass_gap": "Case-II-Massenlücke: Nicht-kommutierende Plaquettes haben Energie >= 1",
    "canon_ij_plaquette_gap_eq_4": "Kanon-Plaquette [i, j] = 2k besitzt exakte Massenlücke 4",
    # S07_NavierStokesAndContact
    "redirect90": "Orthogonale 90-Grad-Geschwindigkeitsumlenkung (-vy, vx) ohne Wirbelstreckung",
    "squareCirculation": "Diskrete Zirkulation um eine Elementarzelle",
    "squareVelocityEnergy": "Quadratische Geschwindigkeitsenergie einer Elementarzelle",
    "dampStepNum": "Zaehler p^k * E der k-stufigen rationalen Stroemungsdaempfung",
    "dampStepDen": "Nenner q^k der k-stufigen rationalen Stroemungsdaempfung",
    "ContactState": "Zwei-Spezies-Kontaktzustand (aktive Stroemungsschicht vs. Wandschicht)",
    "contactExchange": "Massenerhaltender Kontakt-Austauschschritt um Flussquant flux",
    "contactImbalance": "Gleichgewichtsabstand wActive - wWall im Kontaktmodell",
    "redirect90_preserves_energy": "Exakte Energieerhaltung unter 90-Grad-Umlenkung",
    "redirect90_orthogonal": "Orthogonalitaet von Eingangs- und umgelenktem Geschwindigkeitsvektor",
    "squareCirculation_zero_under_pure_redirect90": "Streckungsfreiheit und Zirkulationsfreiheit unter reiner 90-Grad-Umlenkung",
    "general_rational_damping_contraction": "Strenge k-stufige Energiekontraktion p^k * E < q^k * E fuer 0 < p < q",
    "canon_6_7_damping_step": "Kanon-Daempfung 6/7 = 1296/1512 ueber beliebige Schrittzahlen k >= 1",
    "contactExchange_conserves_mass": "Exakte Gesamtmassenerhaltung im Zwei-Spezies-Kontaktmodell",
    "contactExchange_contracts_gap": "Monotone Kontraktion zum Kontaktgleichgewicht",
    "crystallographic_trace_bound": "Case-II-Obstruktion: Ganzzahlige Drehspuren tr^2 <= 4 liegen strikt in {-2, -1, 0, 1, 2}",
    # S08_PoincareAndRicciS3
    "Complex3D": "Endlicher 3D-Zellkomplex (Ecken v, Kanten e, Flaechen f, 3-Zellen c)",
    "Link2D": "2D-Umgebungslink einer Ecke im 3D-Zellkomplex (v, e, f)",
    "eulerChar3D": "3D-Euler-Poincare-Charakteristik v - e + f - c",
    "eulerChar2D": "2D-Euler-Charakteristik v - e + f",
    "s3Cell5": "Kanonische 5-Zellen-Zerlegung (Pentachoron) der 3-Sphaere S^3",
    "s3Cell8": "Kanonische 8-Zellen-Zerlegung (Tesserakt-Rand) der 3-Sphaere S^3",
    "s3Cell16": "Kanonische 16-Zellen-Zerlegung der 3-Sphaere S^3",
    "tetraLink2D": "Tetraeder-Umgebungslink (2-Sphaere S^2, chi_2 = 2)",
    "octaLink2D": "Oktaeder-Umgebungslink (2-Sphaere S^2, chi_2 = 2)",
    "EdgeStep3D": "Diskreter 3D-Gitterkantenschritt (dx, dy, dz)",
    "loopWinding": "Ganzzahliger Windungsvektor eines geschlossenen 3D-Gitterpfads",
    "isContractibleLoop": "Kontrahierbarkeitspraedikat loopWinding = (0, 0, 0)",
    "canonPlaquetteLoopXY": "Elementare geschlossene Plaquette-Schleife in der xy-Ebene",
    "torusMeridianLoopX": "Nicht-kontrahierbare Meridian-Windungsschleife auf dem 3-Torus",
    "sumIntList": "Gesamtsumme einer beliebigen ganzzahligen N-Zellen-Liste",
    "ricciRelaxPair": "Paarweiser diskreter Ricci-Kruemmungsausgleich zwischen zwei Nachbarzellen",
    "ricciStepList": "Verallgemeinerter diskreter Ricci-Flussschritt ueber beliebige N-Zellen-Listen",
    "canon_s3_cells_euler_zero": "Alle kanonischen S^3-Zellkomplexe erfuellen chi_3 = 0",
    "canon_s2_links_euler_two": "Alle kanonischen 2-Sphaeren-Links erfuellen chi_2 = 2",
    "canon_plaquette_loop_contractible": "Elementare 3D-Plaquettes sind kontrahierbar (pi_1 = 1)",
    "ricciRelaxPair_conserves_sum": "Exakte Kruemmungssummenerhaltung im paarweisen Ricci-Schritt",
    "ricciRelaxPair_contracts_gap": "Monotone Glaettung von Kruemmungsdifferenzen",
    "ricciStepList_conserves_sum_bound": "Induktive Summenerhaltung fuer N-Zellen-Ricci-Fluss",
    "ricciStepList_conserves_sum": "Hauptsatz: Diskreter Ricci-Fluss erhaelt Gesamtkruemmung ueber beliebige Zellenlisten",
    "s3_unit_anchors_norm_8": "Kopplung zwischen S^3-Zellkomplexen und den 8 unitären Lipschitz-Quaternionen",
    "torus_loop_not_contractible": "Case-II-Obstruktion: Nicht-triviale 3-Torus-Windung ist nicht kontrahierbar",
    # S09_ObservationAndCalibration
    "FlipBand": "Koordinatenfreies Flip-Budget-Band (w0 ungestoert + wFlip geflippt = Budget B)",
    "flipBudget": "Gesamtbudget B = w0 + wFlip eines Flip-Bands",
    "BandActiveOnScale": "Beobachtbarkeitspraedikat: Band ist weder leer noch gesaettigt (0 < w0 und 0 < wFlip)",
    "VectorCoversScale": "Vektorielle Mehrband-Rueckgewinnung: mindestens ein Band deckt die Skala aktiv ab",
    "centeredDivMod": "Verallgemeinerte zentrierte Division modulo D = 2 * H mit Rest in [-H, H]",
    "TriDecision": "Dreiwertige Schranken-Entscheidung (below, uncertain, above)",
    "decideWithBound": "Entscheidungsoperator mit asymmetrischem Unschaerfeband (dL - q, dL + p)",
    "hamiltonAllocate": "Exakte ganzzahlige Hamilton-Restzuteilung (erhaelt totalSlots verlustfrei)",
    "calibrateByKnownAnswer": "Bekannte-Antwort-Kalibrierung aus einem Referenz-Ankerpaar",
    "centeredDivMod_exact_and_in_band": "Exakte Zerlegung x = q*(2H) + r mit -H <= r <= H fuer jedes H > 0",
    "centeredDivMod_diff_window": "Fensterschranke [-2H, 2H] fuer zentrierte Restdifferenzen",
    "canon_1512_and_2990_centered_windows": "Kanon-Instanzen fuer D = 1512 (H = 756) und D = 2990 (H = 1495)",
    "decideWithBound_sound": "Korrektheit der dreiwertigen Schranken-Klassifikation",
    "sumNat_div_le_mul": "Abrundungsschranke der proportionalen Ganzzahl-Quotienten",
    "hamiltonAllocate_conserves_total": "Exakte Summenerhaltung sumNat (hamiltonAllocate weights totalSlots) = totalSlots",
    "calibrateByKnownAnswer_exact_on_reference": "Exakte Reproduktion des Referenz-Ankers unter Kalibrierung",
    "vector_recovers_scalar_blind_spot": "Case-II-Obstruktion: Vektorielle Mehrband-Abdeckung ueberwindet skalare Saettigung",
    # S10_GrandSynthesis
    "GrandSystemSnapshot": "Kompaktes System-Zertifikat ueber einen durchgaengigen Ganzzahl-Zustand ueber S01-S09",
    "ganders_grand_synthesis_master": "Case-I-Master-Theorem: Verbindet alle 10 Saeulen S01-S10 in einem konstruktiven Gesamtsatz",
    "ganders_case_ii_obstructions_master": "Case-II-Master-Theorem: Vereint alle vier fundamentalen Obstruktionen (Explosion, Mass Gap, Torus-Windung, Vektor-Rueckgewinnung)",
    # S11_PachnerAndHurwitz24
    "PachnerMove3D": "Bistellare 3D-Pachner-Flips (move14, move23, move41, move32)",
    "applyPachner3D": "Wendet einen elementaren bistellaren Pachner-Move auf einen 3D-Zellkomplex an",
    "applyPachnerChain": "Wendet eine beliebige endliche Folge von Pachner-Moves rekursiv an",
    "hurwitz24Scaled": "Die 24 Eckpunkte des regulaeren 24-Zellers auf S^3 (skaliert mit 2 auf LipQuat)",
    "pachner3D_preserves_eulerChar3D": "Exakte Invarianz von chi_3 unter jedem einzelnen Pachner-Move",
    "pachnerChain_preserves_eulerChar3D": "Exakte Invarianz von chi_3 unter beliebigen Pachner-Ketten",
    "s3_pachner_chain_always_euler_zero": "Jede beliebige Pachner-Verfeinerung der 3-Sphaere erhaelt chi_3 = 0",
    "hurwitz24_count_and_shell_norm_4": "Alle 24 Knoten des 24-Zellers liegen auf der S^3-Schale mit Normquadrat 4",
    "hurwitz24_gauge_shell_invariant": "Die gesamte 24-Zeller-Schale (Normsumme 96) ist invariant unter beliebigen S^3-Eichketten",
    "pachner_cannot_change_topology": "Case-II-Obstruktion: Kein Pachner-Pfad kann die topologische Euler-Invariante aendern",
    # S11_PachnerAndHurwitz24
    "PachnerMove3D": "Bistellare 3D-Pachner-Flips (move14, move23, move41, move32)",
    "applyPachner3D": "Wendet einen elementaren bistellaren Pachner-Move auf einen 3D-Zellkomplex an",
    "applyPachnerChain": "Wendet eine beliebige endliche Folge von Pachner-Moves rekursiv an",
    "hurwitz24Scaled": "Die 24 Eckpunkte des regulaeren 24-Zellers auf S^3 (skaliert mit 2 auf LipQuat)",
    "pachner3D_preserves_eulerChar3D": "Exakte Invarianz von chi_3 unter jedem einzelnen Pachner-Move",
    "pachnerChain_preserves_eulerChar3D": "Exakte Invarianz von chi_3 unter beliebigen Pachner-Ketten",
    "s3_pachner_chain_always_euler_zero": "Jede beliebige Pachner-Verfeinerung der 3-Sphaere erhaelt chi_3 = 0",
    "hurwitz24_count_and_shell_norm_4": "Alle 24 Knoten des 24-Zellers liegen auf der S^3-Schale mit Normquadrat 4",
    "hurwitz24_gauge_shell_invariant": "Die gesamte 24-Zeller-Schale (Normsumme 96) ist invariant unter beliebigen S^3-Eichketten",
    "pachner_cannot_change_topology": "Case-II-Obstruktion: Kein Pachner-Pfad kann die topologische Euler-Invariante aendern",
    # S12_EnstrophyAndWilson4D
    "PlaquetteLink4D": "4D-Gitter-Plaquette aus zwei nicht-abelschen Lipschitz-Quaternionen-Links",
    "wilsonLoop4DAction": "Gesamte ganzzahlige Wilson-Loop-Wirkung ueber eine Liste von 4D-Plaquettes",
    "activePlaquetteCount": "Zaehlt die nicht-kommutierenden Plaquettes in einem 4D-Wilson-Loop",
    "unrestrainedStretchStep": "Ungebremster Streckungsoperator 2^k * omega0 (Kontrastmodell ohne redirect90)",
    "no_discrete_enstrophy_blowup": "Hauptsatz: Kein diskreter Navier-Stokes-Blow-up unter redirect90 und k-stufiger 6/7-Daempfung",
    "wilsonLoop4DAction_nonneg": "Nicht-Negativitaet der gesamten 4D-Wilson-Loop-Wirkung",
    "wilson_loop_additive_mass_gap": "Skalenstabile 4D-Wilson-Loop-Massenluecke: Action >= activePlaquetteCount",
    "unrestrained_stretching_blows_up": "Case-II-Obstruktion: Ungebremste Wirbelstreckung sprengt jede beliebige Energieschranke M",
    # S13_RiemannBsdAndComplexity
    "safePrimeCriticalPoint": "Kanonischer kritischer Punkt (q, 2q, 2q+1) zu einer Safe-Prime-Stufe",
    "EllipticCurveMod": "Ganzzahlige Weierstrass-Kurve y^2 = x^3 + a*x + b (mod p)",
    "isEllipticPointMod": "Entscheidbarer Punkt-Test auf E(F_p)",
    "countAffinePointsRow": "Zaehlt affine Kurvenpunkte in einer Spalte x modulo p",
    "countAffinePointsGrid": "Zaehlt alle affinen Kurvenpunkte ueber {0,...,p-1}^2",
    "countEllipticPointsMod": "Gesamte projektive Punktanzahl #E(F_p) inkl. Punkt im Unendlichen (+1)",
    "safePrime_zero_spectral_excess": "Riemann-Safe-Prime-Kopplung: Normdefekt = 0 und Spiegel-Exzess = 0 fuer jedes q",
    "canon_bsd_safe_prime_point_counts": "Konstruktive Punktzaehlung #E(F_p) fuer y^2 = x^3 + x + 1 auf den Safe-Primes p = 5, 11, 23",
    "sat3_unsat_vs_single_clause_gap": "Case-II-Obstruktion: Unloesbares 8-Klausel-3-SAT (0 Loesungen) vs. Einzelklausel (7 Loesungen)",
    # S14_UltimateSynthesis
    "ResearchEpochSnapshot": "Vollstaendiges Forschungs-Zertifikat ueber alle 13 Saeulen S01-S13",
    "ganders_2026_ultimate_certificate": "Ultimatives Gesamt-Theorem: Verschmilzt den 10-Saeulen-Kern mit Pachner/24-Zeller, Enstrophie/Wilson4D und Riemann/BSD/3-SAT",
    "ganders_2026_all_obstructions": "Vereint alle fundamentalen Case-II-Obstruktionen ueber S01-S13 in einem Gesamtsatz",
    "Vec3Int": "Diskretes 3D-Gittervektorfeld (vx, vy, vz) auf Int",
    "GridCube2": "2x2x2-Elementarzelle fuer diskrete Skalarfelder auf Int",
    "VecCube2": "2x2x2-Elementarzelle fuer diskrete 3D-Vektorpotentiale",
    "discreteGrad000": "Diskreter Gradient grad phi an der Basisecke (0,0,0)",
    "discreteCurl": "Diskrete Rotation rot A ueber die drei Achsen-Plaquettes",
    "curlOfGrad": "Diskrete Rotation eines Gradientenfeldes rot(grad phi)",
    "divOfCurl": "Diskrete Divergenz der Rotation div(rot A) ueber alle 6 Wuerfelflaechen",
    "vec3NormSq": "Quadratische 3D-Enstrophie vx^2 + vy^2 + vz^2 eines Wirbelvektors",
    "curl_of_grad_zero": "Exakte Identitaet d^2 = 0 (Teil 1): rot(grad phi) = 0 auf 3D-Gittern",
    "div_of_curl_zero": "Exakte Identitaet d^2 = 0 (Teil 2): div(rot A) = 0 auf 3D-Gittern",
    "grad_field_zero_enstrophy": "Wirbelfreie Gradientenfelder haben exakt Enstrophie 0",
    "nonzero_int_sq_ge_one": "Hilfslemma: Jede ganze Zahl x != 0 erfuellt x^2 >= 1",
    "dec_1512_enstrophy_coupled": "Kopplung von d^2 = 0 mit dem zentrierten 1512-Kern (H=756) und der 6/7-Enstrophie-Schranke",
    "nontrivial_curl_obstructs_potential": "Case-II-Obstruktion: Nicht-verschwindende Rotation ist kein Gradientenfeld und hat Enstrophie >= 1",
    "TripleHodgeCycle2": "Elementarer Z_4-invarianter 2-Zykel ueber dem Triple-Teleskopring Z[1/10, 1/13, 1/23]",
    "hodgePlaquetteBoundary": "Rand-Funktional d einer geschlossenen 4-Kanten-Plaquette",
    "hodgeDecompositionWeight": "Gesamtes Mantissen-Gewicht einer endlichen Hodge-Zykel-Zerlegung",
    "hodgeEnergySq": "Quadratische Hodge-Zykel-Energie einer Zerlegung",
    "rot90HodgeCycle": "90-Grad-Phasendrehung (Z_4) eines elementaren Hodge-Zykels",
    "canonHodgeCycle": "Kanonischer Test-Hodge-Zykel auf (dimI=0, dimJ=1)",
    "hodge_cycle_boundary_zero": "Jeder elementare TripleHodgeCycle2 ist exakt geschlossen (dc = 0)",
    "hodge_cycle_rot90_invariant": "Z_4-Drehinvarianz der Geschlossenheit und Energie eines Hodge-Zykels",
    "hodge_triple_refinement_additive": "Kanonische 10 + 13 = 23 Teleskop-Additivitaet auf Hodge-Zykeln",
    "hodge_decomposition_energy_nonneg": "Nicht-Negativitaet der Hodge-Zykel-Energie ueber beliebige Zerlegungen",
    "open_chain_not_hodge_cycle": "Case-II-Obstruktion: Offene Ketten mit wOut != wIn haben Randdefekt != 0 und Energie >= 1",
    "Final2026Certificate": "Gesamt-Zertifikat ueber alle 17 Saeulen (S01-S17)",
    "ganders_2026_17_pillars_master": "Master-Theorem der 17-Saeulen-Architektur (S01-S17)",
    "bsdFrobeniusTrace": "Lokale Frobenius-Spur a_p = p + 1 - #E(F_p) einer elliptischen Kurve mod p",
    "bsdLocalEulerDenominator": "Lokaler BSD-Euler-Faktor-Nenner 1 - a_p * T + p * T^2",
    "bsd_local_factor_identity": "Algebraische Identitaet des lokalen BSD-Euler-Faktors an T = 1",
    "canon_bsd_safe_prime_traces": "Konstruktive Frobenius-Spuren a_5 = -3, a_11 = -2, a_23 = -4",
    "bsd_safe_prime_product_positive": "Positivitaet des lokalen BSD-Euler-Produkts ueber Safe-Primes",
    "coupledVarianceFactor": "Kovarianz-Verstaerkungsfaktor k*q + k*(k-1)*p ueber k Uebergaenge",
    "scaleVarianceBound": "Kreuzmultiplizierte Skalen-Varianzschranke r^4 * sigma^2 * V_k",
    "IsPredictableChange": "Praedikat fuer vorhersagbare Signalaenderung B^2 * Delta^2 > scaleVarianceBound",
    "drift_dominates_noise_threshold": "Dominanz-Schwelle N * b^2 > sigma^2 fuer linearen Drift ueber Rauschen",
    "predictable_change_nonzero_signal": "Case-I-Garantie: Vorhersagbare Aenderung erzwingt Delta != 0",
    "alternating_pair_zero_contrast": "Exakter Null-Kontrast alternierender Paare (+a) + (-a) = 0",
    "alternating_zero_contrast_obstructs_predictability": "Case-II-Obstruktion: Alternierender Null-Kontrast ist nicht vorhersagbar",
    "SharedFace": "Orientierte Kontaktflaeche zwischen zwei benachbarten 3D-Gitterwuerfeln",
    "IsBalancedInterface": "Fluss-Gleichgewicht fluxOut + fluxIn = 0 an einer inneren Grenzflaeche",
    "netInterfaceFlux": "Netto-Flussdefekt einer inneren Kontaktflaeche",
    "totalGridDivergence": "Gesamt-Divergenz eines N^3-Gitterverbunds",
    "balanced_interfaces_cancel": "Teleskop-Ausloeschung aller inneren Kontaktflaechen bei Fluss-Gleichgewicht",
    "discrete_stokes_n3_curl_global_zero": "Globaler diskreter Satz von Stokes: div(rot A) = 0 ueber beliebige N^3-Gitter",
    "unbalanced_interface_creates_defect": "Case-II-Obstruktion: Unausgeglichene Grenzflaeche erzeugt Flussdefekt",
    "HodgeForm4D2": "Diskrete 2-Form auf den 6 Basis-Ebenen eines 4D-Gitterkomplexes",
    "hodgeStar4D": "Diskreter 4D-Hodge-Sternoperator * auf 2-Formen",
    "hodgeFormNormSq": "Quadratische euklidische Norm einer 4D-2-Form",
    "selfDualDouble4D": "Selbstduale Projektion omega + *omega einer 4D-2-Form",
    "antiSelfDualDouble4D": "Anti-selbstduale Projektion omega - *omega einer 4D-2-Form",
    "hodgeStar4D_involutive": "Involutions-Gesetz *(*omega) = omega des diskreten 4D-Hodge-Sterns",
    "hodgeStar4D_preserves_normSq": "Isometrie-Invarianz ||*omega||^2 = ||omega||^2 unter dem 4D-Hodge-Stern",
    "hodge4D_selfdual_fixed": "Fixpunkt-Eigenschaft *(omega + *omega) = omega + *omega selbstdualer Formen",
    "hodge4D_antiselfdual_neg": "Vorzeichenwechsel *(omega - *omega) = -(omega - *omega) anti-selbstdualer Formen",
    "SatisfiesHasseWeilBound": "Diskrete Hasse-Weil-Schranke a_p^2 <= 4*p fuer elliptische Kurven mod p",
    "bsdPartialProduct": "Exaktes ganzzahliges Partialprodukt (Prod p, Prod #E(F_p))",
    "canon_bsd_satisfies_hasse_weil": "Konstruktive Verifikation der Hasse-Weil-Schranke fuer p = 5, 11, 23",
    "bsd_partial_product_positive": "Monotone Punktverstaerkung Prod p < Prod #E(F_p) bei negativen Frobenius-Spuren",
    "coupledRicciPachnerStep": "Gekoppelter Schritt aus lokalem 3D-Pachner-Flip und diskreter Ricci-Glaettung",
    "coupled_ricci_pachner_preserves_invariants": "Simultane Invarianz von Euler-Charakteristik chi_3 und Gesamtkruemmung",
    "coupled_ricci_pachner_s3_always_zero": "Stabilitaet der 3-Sphaere S^3 (chi_3 = 0) unter gekoppeltem Ricci-Pachner-Fluss",
    "prime_year_2027_safe_prime_certificate": "Safe-Prime-Zertifikat fuer die Primzahl 2027 = 2 * 1013 + 1",
    "ganderni_24_pillars_master_2027": "Gesamt-Zertifikat ueber die 24-Saeulen-Architektur (S01-S24)",
    "SatBandwidthProfile": "Beobachtungsprofil (Variablenanzahl, Bit-Slots, aktive Flip-Baender)",
    "stateSpaceSize": "Zustandsraumgroesse 2^numVars eines diskreten Suchraums",
    "observerCapacity": "Maximale Beobachtungskapazitaet 2^bitSlots eines Sensors",
    "HasSufficientBandwidth": "Kapazitaets- und Mehrband-Abdeckungs-Praedikat",
    "sufficient_bandwidth_implies_var_bound": "Case-I-Garantie: Ausreichende Kapazitaet erzwingt numVars <= bitSlots",
    "canon_3var_bandwidth_sufficient": "Kanonische 3-Variablen-Instanz mit 3 Bit-Slots und aktiver Bandabdeckung",
    "underdimensioned_bandwidth_obstruction": "Case-II-Obstruktion: Zu wenige Bit-Slots (b < n) erzwingen Zustands-Kollisionen",
    "sat3_bandwidth_and_unsat_obstruction": "Kombinierte Bandbreiten- und 3-SAT-Unsat-Obstruktion",
    "IsFermatQuarticTriple": "Praedikat fuer nicht-triviale ganzzahlige Loesungen von x^4 + y^4 = z^2",
    "pythagorean_second_power_exists": "Case-I-Kontrast: Euklid-Tripel loesen x^2 + y^2 = z^2 auf dem Einheitskreis",
    "int_sq_mod_eq": "Allgemeines Quadrat-Rest-Lemma (x*x) % m = ((x%m)*(x%m)) % m",
    "int_sq_mod4_zero_or_one": "Quadratische Reste modulo 4 liegen strikt in {0, 1}",
    "odd_fourth_mod4_eq_one": "Vierte Potenzen ungerader ganzer Zahlen haben immer Rest 1 modulo 4",
    "two_odd_fourths_cannot_sum_to_square": "Case-II-Obstruktion: Zwei ungerade vierte Potenzen ergeben nie ein Quadrat",
    "even_fourth_sum_factor16": "Faktorisierungs-Identitaet (2a)^4 + (2b)^4 = 16*(a^4 + b^4)",
    "mod16_sq_zero_implies_mod4_zero": "Teilbarkeitslemma 16 | z^2 -> 4 | z",
    "even_fermat_quartic_descends": "Case-II-Abstiegsschritt: Gerade Loesungen von x^4 + y^4 = z^2 teilen sich exakt durch 2 und 4",
    "scaled_intPow_factor": "Allgemeines Potenz-Skalierungsgesetz intPow (c*a) k = intPow c k * intPow a k",
    "IsErdosStrausSolution": "Kreuzmultiplizierte Erdoes-Straus-Gleichung 4xyz = n(xy + xz + yz) mit x,y,z > 0",
    "erdos_straus_of_identity": "Allgemeiner Stammbruch-Konstruktor aus bilinearen Ganzzahl-Identitaeten",
    "erdos_straus_split_lemma": "Symmetrisches Stammbruch-Reduktionslemma n*(1+m) = 4*a*m",
    "erdos_straus_mod4_zero": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 4k",
    "erdos_straus_mod4_two": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 4k + 2",
    "erdos_straus_mod4_three": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 4k + 3",
    "erdos_straus_n1_impossible": "Case-II-Obstruktion: Fuer n = 1 existiert keine positive Stammbruch-Zerlegung",
    "erdos_straus_mod3_zero": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 3k",
    "erdos_straus_mod8_five": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 8k + 5",
    "erdos_straus_mod6_five": "Konstruktive Erdoes-Straus-Zerlegung fuer alle n = 6j + 5",
    "mod24_residue_covered": "Vollstaendigkeitslemma fuer alle 23 Restklassen r != 1 modulo 24",
    "mod24_sieve_reduces_to_mod24_one": "Hauptsatz: Konstruktive Erdoes-Straus-Zerlegung fuer alle n >= 2 mit n % 24 != 1",
    "collatzStep": "Diskreter Collatz-Schritt (n/2 bei gerade, 3n+1 bei ungerade)",
    "collatzIter": "k-fache Iteration des Collatz-Operators auf Nat",
    "stripPrimeAux": "Teilt alle Potenzen eines Primteilers p aus m heraus",
    "radicalFastAux": "Schnelle Faktor-Extraktion fuer das quadratfreie Radikal rad(n)",
    "radicalNat": "Quadratfreies Radikal rad(n) als Produkt der Primteiler von n",
    "collatz_cycle_4_2_1": "Case-I-Zyklusinvariante: 4 -> 2 -> 1 -> 4",
    "collatz_mod4_one_descends": "Case-I-Kontraktion: Alle n = 4m + 1 (m >= 1) fallen in 3 Schritten auf 3m + 1 < n",
    "collatz_mod4_three_grows": "Case-II-Expansion: Alle n = 4m + 3 steigen in 2 Schritten auf 6m + 5 > n",
    "abc_canon_triples_subcritical": "abc-Radikal-Zertifikat c < rad(abc) fuer 10 + 13 = 23 (2990) und 5 + 8 = 13",
    "ganders_30_pillars_epoch_2027_master": "Master-Theorem ueber alle 30 Saeulen (S01-S30) zum Start ins Jahr 2027",
    "erdos_straus_mul_lift": "Multiplikations-Lift: Erdoes-Straus-Loesung fuer d liftet auf d * m",
    "erdos_straus_mod40_thirteen": "Konstruktive Erdoes-Straus-Zerlegung fuer n = 40s + 13 (Basis 5 & 8)",
    "mod24_one_composites_solved": "Loesungsnachweis fuer zusammengesetzte n ≡ 1 mod 24 (25, 49, 121)",
    "erdos_straus_four_a_minus_one": "Allgemeiner 4a - 1 Stammbruch-Generator ueber Split-Lemma",
    "erdos_straus_base7_interval": "Versetzte Intervallfamilie n = 28s + 3 (Basis 7 / 35)",
    "erdos_straus_base13_interval": "Versetzte Intervallfamilie n = 52s + 15 (Basis 13 / 2990)",
    "erdos_straus_base23_interval": "Versetzte Intervallfamilie n = 92s + 67 (Basis 23 = 10 + 13 / 2990)",
    "IsOffsetIntervalCovered": "Mehrkanal-Klassifikator ueber die versetzten Intervalle {24, 40, 28, 52, 92}",
    "offset_triple_base_sieve_constructive": "Hauptsatz: Konstruktive Erdoes-Straus-Zerlegung fuer jedes vom Mehrkanal-Sieb erfasste n",
    "ganders_7_13_23_macro_frame": "7-13-23-Sirius-Makrorahmen (10*7*13*23^2 = 481390) & Teilerfremdheit",
    "parabelTakt": "Nullstellenfreier Parabeltakt Omega_m = f + kappa * (m - m0)^2",
    "parabelTakt_strictly_positive": "Theorem 3: Strenge Positivitaet Omega_m >= 1 des Parabeltakts",
    "jules_time_dilation_strict": "Theorem 13: Quantisierte Eigenzeitdehnung aus Ruhe-Jules-Zuwachs",
    "int_ediv_anti_mono": "Kernel-natives Antitonie-Lemma der ganzzahligen Division a / d2 <= a / d1",
    "discreteGravityPotential": "Diskretes 1/r-Schalenpotenzial W_0(r) = W_0^inf + Sigma_0 / (4*r)",
    "discreteGravityPotential_monotone": "Theorem 9: Monotoner Abfall des 1/r-Gravitationspotenzials mit Schalenradius r",
    "mini_universe_and_standing_wave": "Kapitel 21 & 22: Exakter 4-Orte-Ring Q_0 -> Q_3 & stehende Jules-Welle",
    "mod26_crt_inverse_exact": "Exakte CRT-Inversion (13*r + 14*q) mod 26 fuer (r mod 2, q mod 13) in 2990 = 26*115",
    "braidEncode3": "Kassel-Turaev 3-Strang-Kodierung (s+q, s-p+q, s-p) mit Invariante a - b + c = s",
    "braidDecode3": "Exakte Umkehrabbildung der 3-Strang-Kodierung",
    "braid3_roundtrip_and_invariant": "Bijektions- und Invarianzbeweis der 3-Strang-Zopfdarstellung",
    "fib8_13_offset_uniqueness": "8-Beobachtungs-Eindeutigkeit: |8*dx + 13*dy| <= 2 auf {0,1,2}^2 erzwingt dx = dy = 0",
    "group_contradiction_prunes_all": "Satz 2: Allgemeines Gruppen-Ausschluss-Theorem (Quotient-Pruning)",
    "december_experiments_canonical_identities": "Kanonische Identitaeten 26*115 = 2990, 334*2990 + 1340 = 10^6 und 4*8 <= 35",
    "mod2990_triple_crt_exact": "Exakte 2990-CRT-Inversion (2691a + 690b + 2600c) mod 2990 & 614 Intervallgrenzen",
    "complex_cube_edge_norm_and_inverse": "Komplexe Wuerfelkante z_e = (a+b) + 2i(a-b): Norm-Identitaet |z_e|^2 = 5(a^2+b^2) - 6ab & Inverse",
    "tableSum8": "Gesamtsumme der acht Oktanten-Zaehler eines 2x2x2-Kontingenzwuerfels",
    "tableNormD8": "Quadratische Konzentrationsnorm D_8 = sum c_i^2 eines 8-Zellen-Zaehlvektors",
    "tableParityBit4": "Gewicht-4-Paritaetsbit b(c) = (sum floor(c_i / 4)) mod 2 zur Trennung mehrdeutiger Raenge",
    "counterexample_family_cs_vs_cs_prime": "Prop. 10 & 12: Unendliche Gegenbeispiel-Familien C_s vs. C_s_prime (gleiches D_8, verschiedenes b(c))",
    "likelihood_ratio_cross_order": "Prop. 1: Logarithmusfreies Likelihood-Ordering via Kreuzmultiplikation A*D < C*B",
    "encode375": "Bijektive 3 x 7 x 5 = 105 Zustandskodierung K = 35*A + 5*B + C",
    "decode375": "Inverse Dekodierung (K/35, (K/5)%7, K%5) fuer K < 105",
    "encode375_bijective": "Satz 1: Bijektionsbeweis der 105er Zustandskodierung",
    "overlap_sharp_bounds": "Satz 3: Scharfe Mengen-Ueberschneidungsschranken max(0, a+b-N) <= t <= min(a,b)",
    "bin2x2Size": "Gesamtumfang s = a + b + c + d einer binaeren 2x2-Verfeinerungstafel",
    "bin2x2DetAbs": "Determinantenbetrag D = |ad - bc| einer 2x2-Verfeinerungstafel",
    "bin2x2ErrorGain": "Treffergewinn g = min(a+c, b+d) - min(a,b) - min(c,d) nach Verfeinerung",
    "binary_sharp_gain_bound": "Satz 9: Universelle scharfe Schranke s * g <= 2 * |ad - bc| fuer alle a,b,c,d : Nat",
    "sharp_bound_examples_and_n8_census": "Schaerfe-Zertifikat [[k,0],[0,k]], Gegenbeleg [[3,1],[2,1]] und N=8-Auszaehlung (6435)",
    "triChannelResiduals3": "Drei-Kanal-Nullsummen-Residuen (3*x_i - (x1+x2+x3)) ohne Division",
    "triChannel_zero_sum_and_shift_invariant": "Case-I/II-Satz: Nullsumme & Invarianz der Paardifferenzen unter gemeinsamem Offset c",
    "pair_loop_closure_tautology": "Tautologie-Nachweis (x1-x2)+(x2-x3)+(x3-x1) = 0",
    "tchVariances2": "Three-Cornered-Hat Einzelvarianz-Zerlegung",
    "tch_negative_variance_guard": "Case-II-Waechter: Verletzte Dreiecksungleichung erzwingt negative Varianzschaetzung",
    "CalibrationGate": "Struktur fuer vorwaerts-chronologische Train/Val/Test-Trennung & Referenz-Freigabe",
    "IsValidCalibrationGate": "Zulaessigkeits-Praedikat mit referenceVerified = true und strikter Zeitordnung",
    "unverified_reference_blocked": "Sperrsatz: Ohne verifizierte unabhaengige Referenz wird jede Korrektur blockiert",
    "reversed_bias_degrades_error": "Regimewechsel-Obstruktion: Vorzeichenwechsel des Bias erhoeht den Testfehler strikt",
    "PartialSolver": "Drei-wertiger partieller Loeser (some true / some false / none = Enthaltung)",
    "IsSoundSolver": "Soundness-Praedikat fuer partielle Loeser",
    "CoveredByFamily": "Abdeckung einer Instanz x durch eine endliche Loeser-Familie",
    "IsRigidInstance": "Starre Instanz x, bei der alle Teilloeser none liefern",
    "not_rigid_iff_covered": "Dualitaetssatz: Nicht-Starrheit <-> Familien-Abdeckung",
    "aggregateSolvers": "Sequentielle Aggregation einer endlichen Loeser-Familie",
    "finite_family_sound_and_total": "Hauptsatz: Sounde endliche Familie ohne starre Instanzen entscheidet total",
    "erdosStrausMod24Solver": "Instanziierung des mod-24-Siebs als sounder partieller Loeser",
    "erdosStrausMod24Solver_is_sound": "Soundness-Beweis des mod-24-Sieb-Loesers",
    "QuantizedTrajectory": "Induktiv indizierte Raumzeit-Trajektorie mit festen Skalenparametern (scale, dt) und Indizes (steps, pos)",
    "spacetimeChart": "Vereinheitlichte Raum- und Zeitkarte (pos, steps * dt) aus Typ-Indizes",
    "trajectory_pos_quantized": "Automatische Gitterquantisierung pos = k * scale",
    "trajectory_causal_lightcone": "Diskreter Lichtkegel -(steps * scale) <= pos <= steps * scale per Typdefinition",
    "sampleTrajectory7_13": "Konkretes 3-Schritt-Beispiel einer quantisierten Trajektorie auf Skala (7, 13)",
    "ScaleZone": "Vier disjunkte Messzonen (unmeasurableNoise, nominal996, transition996_998, extremeHigh998_100)",
    "ScaleEnvelope": "Skalen-Huellkurve mit Instrumenten-Rauschgrenze noiseFloor, 99,6%-Deckel und 99,8%-Extremgrenze",
    "canonicalEnvelope996": "Kanonische 99,6% / 99,8%-Huellkurve in Basispunkten (20, 9960, 9980)",
    "classifyOneSided": "Klassifikation im einseitigen Messbereich [0, inf) mit harter Null-Untergrenze",
    "plotOneSided": "Auftragungswert im einseitigen Bereich [0, maxNominal]",
    "oneSided_bounds_and_zero_floor": "Beweis der Null-Untergrenze, 99,6%-Streuungsschranke und 99,8%-Extremtrennung",
    "classifySymmetricSigned": "Symmetrische Klassifikation im Vorzeichenbereich (-inf, +inf) ueber |z| <= 99,6%",
    "plotSymmetricSigned": "Vorzeichenerhaltender Auftragungswert in [-maxNominal, +maxNominal]",
    "symmetric_signed_abs_bounded": "Symmetrie- und Beschraenktheitssatz fuer +/- Messwerte ueber Int.natAbs",
    "TrackedScaleStats": "Mitgefuehrter Zaehlerstand fuer Rausch-, Nominal- und Extrem-Ereignisse",
    "updateTrackedStats": "Laufende Aktualisierung des Skalen-Zaehlerstands bei jeder Messung",
    "updateTrackedStats_preserves_invariant": "Invariantenbeweis noise + nominal + extreme <= totalCount",
    "anchor5": "Die 5 Quartils-Stuetzstellen k * 2500 (0 %, 25 %, 50 %, 75 %, 100 %)",
    "classifyQuart5": "Quartils-Klassifikation (0..4) im 5-Anker-Raster auf [0, 10000]",
    "anchor5_grid_exact": "Exaktheits- und Symmetriebeweis des 5-Anker-Quartilsrasters",
    "anchor7": "Die 7 aequidistanten Stuetzstellen 20 + k * 1660 (k = 0..6) von 0,2% bis 99,8% mit Median 5000",
    "anchor7_grid_exact": "Symmetrie- und Medianbeweis anchor7(3) = 5000 sowie anchor7(k) + anchor7(6-k) = 10000",
    "classifyCore7": "Kern-Klassifikation in 7 Klassen (0..6) auf dem Intervall [20, 9980] (0,2% bis 99,8%)",
    "classifyCore7_bounds_and_median": "Schranken- und Medianzertifikat fuer das 7-Klassen-Kernraster",
    "classifyFull13": "Voll-Klassifikation in 13 Klassen (0..12) auf [0, 10000] mit Randklassen [0,20), [4980,5020), [9980,10000] und 10x 992 bp",
    "classifyFull13_exact_partition": "Exakter Zerlegungsbeweis der 13 Klassen (20 + 5*992 = 4980, 5020 + 5*992 = 9980)",
    "tripleClassify5_7_13": "Dreifach-Anker-Bestimmung (c5, c7, c13) direkt aus dem Ur-Messwert x ohne Kettenrundung",
    "triple_anchor_unification": "Zertifikat der gemeinsamen Median-Stuetze 5000 und der Stuetzpunkt-Tupel (0,2500,5000,7500,10000)",
}

files = sorted(glob.glob("project/src/V*.lean"))
entries = []
file_contents = {}

decl_re = re.compile(r"^(def|structure|inductive|theorem)\s+([A-Za-z0-9_]+)")

def extract_doc(lines, idx0):
    j = idx0 - 1
    while j >= 0 and not lines[j].strip():
        j -= 1
    if j >= 0 and lines[j].strip().endswith("-/"):
        buf = []
        while j >= 0:
            t = lines[j].strip()
            buf.append(t)
            if t.startswith("/--"):
                raw = " ".join(reversed(buf))
                return raw.removeprefix("/--").removesuffix("-/").strip()
            j -= 1
    return None

for path in files:
    mod_name = os.path.splitext(os.path.basename(path))[0]
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    file_contents[mod_name] = "".join(lines)
    for lineno, line in enumerate(lines, start=1):
        m = decl_re.match(line)
        if m:
            kind, name = m.group(1), m.group(2)
            entries.append({
                "mod": mod_name,
                "line": lineno,
                "kind": kind,
                "name": name,
                "doc": extract_doc(lines, lineno - 1),
            })

# Ermittle Aufrufstellen in nachfolgenden Modulen (und im selben Modul)
mod_order = [os.path.splitext(os.path.basename(p))[0] for p in files]
mod_rank = {m: i for i, m in enumerate(mod_order)}

for e in entries:
    token_re = re.compile(r"\b" + re.escape(e["name"]) + r"\b")
    same_mod_refs = 0
    downstream_mods = []
    for m in mod_order:
        text = file_contents[m]
        # Kommentare grob ausblenden für saubere Treffer
        code_lines = [
            ln for ln in text.splitlines()
            if not ln.lstrip().startswith("--")
        ]
        code_only = "\n".join(code_lines)
        matches = len(token_re.findall(code_only))
        if m == e["mod"]:
            same_mod_refs = max(0, matches - 1)
        elif mod_rank[m] > mod_rank[e["mod"]] and matches > 0:
            downstream_mods.append(f"`{m}` ({matches}x)")
    e["same_mod_refs"] = same_mod_refs
    e["downstream"] = downstream_mods

out = []
out.append("# Lebendes Funktions- & Kausalketten-Register (`FUNCTION_REGISTRY.md`)\n")
out.append("Dieses Dokument wird automatisch durch `./GAW/13_scripts/verify_architecture.sh` (`GAW/13_scripts/update_registry.py`) aus dem Quellcode generiert.\n")
out.append("Es listet **alle Definitionen (`structure`, `inductive`, `def`, `theorem`) exakt in der Reihenfolge ihrer Entstehung** über die serielle Kette (`V01 → V02 → ... → V16`) auf, dokumentiert ihren Zweck (vorrangig aus Lean-Docstrings `/-- ... -/`, sonst aus `PURPOSES`) und zeigt alle **Abhängigkeiten und Aufrufstellen in Folge-Säulen** (Impact-Analyse).\n")
out.append("## Kompass-Übersicht (`V01`–`V16`)\n")
out.append("| Säule | Symbole | Dokumentiert | Direkt-Anker |")
out.append("| :--- | ---: | ---: | :--- |")
for m in mod_order:
    me = [x for x in entries if x["mod"] == m]
    documented = sum(1 for x in me if x["doc"] or x["name"] in PURPOSES)
    out.append(f"| `{m}` | {len(me)} | {documented} / {len(me)} | [Zur Säule](#säule-{m.lower()}) |")
out.append("")

current_mod = None
for idx, e in enumerate(entries, start=1):
    if e["mod"] != current_mod:
        current_mod = e["mod"]
        out.append(f"\n## Säule `{current_mod}`\n")
        out.append("| # | Typ | Symbol (Zeile) | Zweck & Mathematische Rolle | Aufrufstellen in Folge-Modulen (Impact) |")
        out.append("| :--- | :--- | :--- | :--- | :--- |")
    purpose = e["doc"] or PURPOSES.get(e["name"], "_Noch nicht dokumentiert — bitte `/-- ... -/` im Lean-Code ergänzen_")
    if e["downstream"]:
        impact = ", ".join(e["downstream"])
    else:
        impact = "— *(noch keine externen Aufrufe)*"
    if e["same_mod_refs"] > 0:
        impact += f" · *intern: {e['same_mod_refs']}x*"
    out.append(f"| {idx} | `{e['kind']}` | **`{e['name']}`** (Z. {e['line']}) | {purpose} | {impact} |")

out.append("\n---\n")
out.append("## Pflegehinweis für neue Säulen (`V01`–`V16`)\n")
out.append("1. Neue Funktionen und Sätze direkt mit `/-- Kurzbeschreibung -/` über der Deklaration in `project/src/V0X_....lean` dokumentieren.\n")
out.append("2. Optionalen Fallback im Dictionary `PURPOSES` in `GAW/13_scripts/update_registry.py` ergänzen.\n")
out.append("3. `./GAW/13_scripts/verify_architecture.sh` ausführen — das Register aktualisiert sich automatisch.\n")

with open("project/FUNCTION_REGISTRY.md", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

print(f"FUNCTION_REGISTRY.md erfolgreich aktualisiert ({len(entries)} Symbole erfasst).")


import glob, os, re as _re
_files = sorted(glob.glob("project/src/V*.lean"))
_rows = ["| Säule | Zeilen | Code | Strukturen | Defs | Theoreme |", "| :--- | ---: | ---: | ---: | ---: | ---: |"]
_tot = [0, 0, 0, 0, 0]
for _fp in _files:
    _txt = open(_fp, encoding="utf-8").read()
    _lines = _txt.splitlines()
    _code = sum(1 for l in _lines if l.strip() and not l.strip().startswith("--"))
    _st = len(_re.findall(r"^(?:structure|inductive)\b", _txt, _re.M))
    _df = len(_re.findall(r"^def\b", _txt, _re.M))
    _th = len(_re.findall(r"^(?:theorem|lemma)\b", _txt, _re.M))
    _vals = [len(_lines), _code, _st, _df, _th]
    _tot = [a + b for a, b in zip(_tot, _vals)]
    _rows.append(f"| `{os.path.basename(_fp)}` | {_vals[0]} | {_vals[1]} | {_vals[2]} | {_vals[3]} | {_vals[4]} |")
_rows.append(f"| **Gesamt ({len(_files)} Säulen)** | **{_tot[0]}** | **{_tot[1]}** | **{_tot[2]}** | **{_tot[3]}** | **{_tot[4]}** |")
for _ist in glob.glob("project/*ISTSTAND.md"):
    _rm = open(_ist, encoding="utf-8").read()
    _rm = _re.sub(r"<!-- STATS_START -->.*?<!-- STATS_END -->", "<!-- STATS_START -->\n" + "\n".join(_rows) + "\n<!-- STATS_END -->", _rm, flags=_re.S)
    open(_ist, "w", encoding="utf-8").write(_rm)
