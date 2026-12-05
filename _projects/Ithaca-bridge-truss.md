---
layout: project
title: Ithaca Pedestrian Bridge Truss Design
description: Design comparison and recommendation for a 12m weight-efficient truss pedestrian bridge (ENGRD 2020)
technologies:
  - Structural analysis
  - Deflection
  - Buckling
featured: true
image: /assets/images/bridge-cover.jpg
imagealt: Truss pedestrian bridge with walkway, as seen from one end
---

## Initial Sketches and Preliminary Analysis

I compared three common truss layouts, each with 6, 2m panels: a Pratt, a Howe and a Warren.

![Sketches of the Pratt, Howe, and Warren truss drafts]({{ '/assets/images/three-trusses.jpg' | relative_url }})

| Truss | Pin joints | Members | Total member length per truss |
|---|---|---|---|
| Pratt | 12 | 21 | 51.7m |
| Howe | 12 | 21 | 51.7m |
| Warren | 13 | 23 | 54.3m |

Pratt/Howe: 10 horizontal x 2m + 5 vertical x 2.5m + 6 diagonal x 3.2m = 51.7m
Warren: 11 horizontal x 2m + 12 diagonal x 2.69m                   = 54.3m

The Pratt and Howe are shorter, so they require less material. The Warren is longer, so it takes more material. From the lengths alone, I expected the Warren to be the worst choice. This was only a preliminary judgment, so I still carried out the full analysis on all three trusses to confirm it. As the cost and mass comparison below shows, the Warren was heavier and more expensive in both materials, so I continued with the Pratt and Howe and compared them on member forces, material, and deflection.

## Free-Body Diagrams and Member-Force Analysis

The 30kN load is split equally between the two trusses, so each carries 15kN. I assumed the load to be carried by the bottom deck, so it acts at the bottom joints as 2.5kN at each interior joint and 1.25kN at each end joint. I used the method of joints, working from the left support and using symmetry for the right half. I did this for all three potential trusses. The free-body diagram, reactions and member forces for each are shown in the images. The loading is the same for all trusses, so so Ax=0 and Ay=Ly=7.5kN for all.

### Pratt truss

![Pratt truss free-body diagram, support reactions and method of joints]({{ '/assets/images/pratt-fbd.jpg' | relative_url }})

The diagonals are 3.2m long, so their vertical and horizontal components are 2.5/3.2 and 2/3.2 of the member force. The largest tension is 8kN (on members EG and GI) and the largest compression is 9kN (on members DF and FH). Member FG carries no force, so the Pratt needs material for a member that carries nothing, but can help with stability.

### Howe truss

![Howe truss free-body diagram, support reactions and method of joints]({{ '/assets/images/howe-fbd.jpg' | relative_url }})

The diagonals are 3.2m long, the same as in the Pratt. The largest tension is 9kN (on members EG and GI) and the largest compression is 8kN (on members AB, DF and FH). The Howe has the smallest Cmax, which is advantageous for buckling.

### Warren truss

![Warren truss free-body diagram, support reactions and method of joints]({{ '/assets/images/warren-fbd.jpg' | relative_url }})

The diagonals are 2.69m long (1m horizontal and 2.5m vertical), so their vertical and horizontal components are 2.5/2.69 and 1/2.69 of the member force. The largest tension is 8.5kN (on members EG anf GI) and the largest compression is 9kN (on member FH), which both occur near the middle of the truss.

### Comparison of the three trusses

All three trusses have similar peak forces, but located in different places.

## Material and Cross-Section Selection

### Stress analysis for material selection

![Property table]({{'/assets/images/property-table.jpeg' | relative_url }})

I applied a factor of safety of 2 by setting the allowable stress to half the material’s yield strength. For each truss, I used the largest tension and compression forces to calculate the minimum required cross-sectional area with A = F / allowable stress. 

![Stress analysis]({{ '/assets/images/stress-analysis.jpg' | relative_url }})

These calculations show that steel needs a smaller cross-sectional area than aluminium because it is stronger, but it is much denser, so a steel bridge would be a lot heavier. I did a cost versus weight comparison to help me pick between the two.

Pratt/Howe (steel): 72mm² x 51700mm x 2 = 0.0074448m³ x 7860kg/m³ = 58.5kg
Pratt/Howe (aluminium): 189.5mm² x 51700mm x 2 = 0.0196m³ x 2710kg/m³ = 53.1kg
Warren (steel): 72mm² x 54300mm x 2 = 0.007819m³ x 7860kg/m³  = 61.5kg
Warren (aluminium): 189.5mm² x 54300mm x 2 = 0.0206m³ x 2710kg/m³ = 55.8kg

For my cost calculations, I used the high end of the raw material price range from [Huaxiao Alloy](https://www.huaxiao-alloy.com/aluminum-vs-steel-weight-strength-cost-comparison.html): $3.50/kg for steel and $8.50/kg for aluminium.

| Truss and material | Mass | Material cost |
|---|---|---|
| Pratt/Howe (steel) | 58.5kg | $204.75 |
| Pratt/Howe (aluminium) | 53.1kg | $451.50 |
| Warren (steel) | 61.5kg | $215.25 |
| Warren (aluminium) | 55.8kg | $474.30 |

From this, I found that 1) It is lightest to build an aluminium Pratt or Howe, 2) It is cheapest to build a steel Pratt or Howe and 3) The Warren is heavier and more expensive in both materials, which confirms my preliminary expectation that it would not work.

Since the requirement emphasizes weight reduction over cost, I picked an aluminium Pratt or Howe.

### Cross-section selection

Between the aluminium Pratt and Howe, I picked a cross section with A = 189.5mm², in order to use the minimum amount of material. I recommend a square cross section because the flat faces can make manufacturing easier. The side of a square with this area is s = 0.01377m (13.77mm).

## Vertical Deflection Calculation

I compared the Pratt and Howe using the unit-load method.

![Unit-load method tables for the Pratt and Howe trusses]({{ '/assets/images/deflection-tables.jpg' | relative_url }})

Under these loading conditions, the Pratt has a maximum vertical deflection (13mm) that is 2.1mm less than the Howe, so I picked the Pratt truss for this design. However, both trusses are within the 25mm upper deflection limit.

### Buckling considerations

Some of the members carrying the largest loads are in compression, so I decided to also design against buckling. For a pinned member and accounting for a FOS of 2: 

![Buckling]({{ '/assets/images/s-buckling.jpg' | relative_url }})

The diagonals are the longest members (3.2m) and carry up to 8kN in compression, which gives s = 0.0411m or 41.1mm. I thne made every member this size for ease of manufacturability while accounting for buckling.

![Buckling sizing calculation]({{ '/assets/images/buckling-sizing.jpg' | relative_url }})

## Total Structural Mass

V = (0.0411m)² x (51.7m per truss x 2 trusses) = 0.1747m³
m = 2710kg/m³ x 0.1747m³ = 473.3kg for the bridge

### Self-weight consideration

473.3kg / 2 = 236.65kg per truss = 4.58kg/m x 9.81 = 0.0449kN/m

The weight of each member was split equally between its two end joints:
Horizontal members (2m):  0.0449kN/m x 2m / 2 ends   = 0.0449kN at each end
Diagonal members (3.2m):  0.0449kN/m x 3.2m / 2 ends = 0.0718kN at each end
Vertical members (2.5m):  0.0449kN/m x 2.5m / 2 ends = 0.0561kN at each end

### Structure stress verification with self-weight

I redid the member-force analysis for the Pratt truss with the self-weight loads added.

![Member-force analysis of the Pratt truss with self-weight]({{ '/assets/images/verification.jpg' | relative_url }})

Tmax = 9.36kN
Cmax = 10.53kN

Axial stress check, A = 41.1mm x 41.1mm = 1689mm²:
Ts = 9360N / 1689mm²  = 5.54MPa
Cs = 10530N / 1689mm² = 6.23MPa

Both stresses are well below the allowable stress of 47.5MPa (yield of 95MPa with a factor of safety of 2), so this design passes the axial stress test with a factor of safety of 2.

### Buckling check with self-weight

Member AB is the longest member (3.2m) and carries the highest compression among the 3.2m members (9.54kN). With a factor of safety of 2, it must carry a critical load of at least 19.08kN. With the 41.1mm section, the critical load of AB is only about 16kN, so this design does not meet the factor of safety for buckling.

![Buckling check and new mass calculation]({{ '/assets/images/buckling-check.jpg' | relative_url }})

Resizing for 19.08kN gives a new side length of s = 42.9mm, which I rounded up to 43mm. With a 43mm section the critical load is about 19.2kN, so this design passes the buckling check with a factor of safety of 2.

### New mass calculation
V = (0.043m)² x (51.7m per truss x 2 trusses) = 0.1912m³
m = 2710kg/m³ x 0.1912m³ = 518kg for the bridge

### Deflection with the final section

The larger section reduces deflection, so this design still meets the deflection requirement.

## Discussion of Comparisons and Design Iterations

The following comparisons led to my final design in four iterations.

**Truss layout.** I analyzed the Pratt, Howe, and Warren trusses. The Warren required 54.3m of members per truss compared to 51.7m for the Pratt and Howe, making it heavier and more expensive for both materials. I therefore narrowed my selection to the Pratt and Howe.

**Material selection.** Aluminium resulted in a lighter design than steel (53.1kg compared to 58.5kg). Although steel was cheaper, the design prioritizes weight reduction, so I selected aluminium.

**Truss selection.** The Pratt had a vertical deflection of 13mm, compared to 15.1mm for the Howe. Since the Pratt deflected less for the same structural mass, I selected it.

**Member sizing.** After including self-weight, the initial side length of 41.1mm did not meet the required factor of safety of 2 against buckling. I increased the side length to 43mm, bringing the total structural mass from 473.3kg to approximately 518kg.

## Final Design and Engineering Recommendations

![Final Pratt truss design]({{ '/assets/images/final-design.jpeg' | relative_url }})

I recommend building two aluminium Pratt trusses with 43*43mm solid square members for the required 12m long, 2.5m high and 2m wide pedestrian bridge. After including the weight of the members, this design meets the minimum factor of safety of 2 against both yielding and buckling as well as the 25mm maximum vertical deflection requirement. The total mass of the bridge is about 518kg.