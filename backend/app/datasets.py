from typing import List

from .models import Dataset, Domain


_DOMAINS: list[Domain] = [
    Domain(
        id="cardiology",
        name="Cardiology",
        description="AI for cardiovascular risk prediction, imaging, and monitoring.",
    ),
    Domain(
        id="oncology",
        name="Oncology",
        description="AI for cancer detection, staging, and treatment planning.",
    ),
    Domain(
        id="radiology",
        name="Radiology",
        description="AI for medical image analysis and workflow optimization.",
    ),
    Domain(
        id="primary_care",
        name="Primary Care",
        description="AI for triage, decision support, and care coordination.",
    ),
    Domain(
        id="mental_health",
        name="Mental Health",
        description="AI for mood monitoring, risk prediction, and therapy support.",
    ),
]


_DATASETS: list[Dataset] = [
    Dataset(
        id="mimic-iv",
        name="MIMIC-IV",
        description="De-identified critical care EHR dataset with vitals, labs, and notes.",
        domain="cardiology",
        source="PhysioNet",
        url="https://physionet.org/content/mimiciv/2.2/",
    ),
    Dataset(
        id="chexpert",
        name="CheXpert",
        description="Labeled chest X-ray dataset for multi-label classification.",
        domain="radiology",
        source="Stanford ML Group",
        url="https://stanfordmlgroup.github.io/competitions/chexpert/",
    ),
    Dataset(
        id="brats",
        name="BraTS",
        description="Brain tumor MRI dataset for segmentation challenges.",
        domain="radiology",
        source="MICCAI",
        url="https://www.med.upenn.edu/cbica/brats2020/data.html"
    ),
    Dataset(
        id="tcga",
        name="TCGA",
        description="Genomic and imaging data across multiple cancer types.",
        domain="oncology",
        source="NCI",
        url="https://www.cancer.gov/tcga",
    ),
    Dataset(
        id="uk-biobank",
        name="UK Biobank",
        description="Large-scale population cohort with imaging and EHR data.",
        domain="cardiology",
        source="UK Biobank",
        url="https://www.ukbiobank.ac.uk/",
    ),
    Dataset(
        id="clpsych",
        name="CLPsych",
        description="Text datasets for mental health signal detection.",
        domain="mental_health",
        source="CLPsych",
        url=None,
    ),

    Dataset(
        id="nhanes",
        name="NHANES",
        description="National Health and Nutrition Examination Survey dataset with health exams, lab tests, and medical history.",
        domain="primary_care",
        source="CDC",
        url="https://www.cdc.gov/nchs/nhanes/index.htm",
    ),

    Dataset(
        id="cprd",
        name="Clinical Practice Research Datalink (CPRD)",
        description="Large longitudinal primary care EHR database used for epidemiology and clinical research.",
        domain="primary_care",
        source="UK NHS",
        url="https://www.cprd.com/",
    ),

    Dataset(
        id="snomed-ehr",
        name="SNOMED EHR Dataset",
        description="Synthetic primary care EHR dataset using SNOMED clinical terminology.",
        domain="primary_care",
        source="SNOMED International",
        url="https://www.snomed.org/",
    ),
]


def get_domains() -> List[Domain]:
    return list(_DOMAINS)


def get_datasets_for_domain(domain_id: str) -> List[Dataset]:
    return [ds for ds in _DATASETS if ds.domain == domain_id]

