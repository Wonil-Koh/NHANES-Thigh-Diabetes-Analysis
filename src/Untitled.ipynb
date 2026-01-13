{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "e08d37f9-2990-470d-a7b2-5cac28078e4f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Loading datasets...\n",
      "Success! Merged Shape: (9254, 188)\n",
      "      SEQN  RIAGENDR  RIDAGEYR\n",
      "0  93703.0       2.0       2.0\n",
      "1  93704.0       1.0       2.0\n",
      "2  93705.0       2.0      66.0\n",
      "3  93706.0       1.0      18.0\n",
      "4  93707.0       1.0      13.0\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import os\n",
    "\n",
    "# 1. Setup paths\n",
    "try:\n",
    "    base_dir = os.path.dirname(os.path.abspath(__file__))\n",
    "except NameError:\n",
    "    base_dir = os.getcwd()\n",
    "\n",
    "# Point to data/raw/ specifically\n",
    "data_raw_dir = os.path.join(base_dir, \"..\", \"data\", \"raw\")\n",
    "\n",
    "files = {\n",
    "    \"demo\": \"DEMO_J.XPT\",\n",
    "    \"muscle\": \"DXX_J.XPT\",\n",
    "    \"sleep\": \"SLQ_J.XPT\",\n",
    "    \"metabolic\": \"BIOPRO_J.XPT\"\n",
    "}\n",
    "\n",
    "# 2. Merge Logic (White-box: Understanding the 'Left Join')\n",
    "def merge_nhanes_data():\n",
    "    print(\"Loading datasets...\")\n",
    "    # Load each file\n",
    "    df_demo = pd.read_sas(os.path.join(data_raw_dir, files[\"demo\"]))\n",
    "    df_muscle = pd.read_sas(os.path.join(data_raw_dir, files[\"muscle\"]))\n",
    "    df_sleep = pd.read_sas(os.path.join(data_raw_dir, files[\"sleep\"]))\n",
    "    df_metabolic = pd.read_sas(os.path.join(data_raw_dir, files[\"metabolic\"]))\n",
    "\n",
    "    # Sequential Left Join on 'SEQN'\n",
    "    # We start with DEMO as the base to keep all participants initially\n",
    "    merged = pd.merge(df_demo, df_muscle, on=\"SEQN\", how=\"left\")\n",
    "    merged = pd.merge(merged, df_sleep, on=\"SEQN\", how=\"left\")\n",
    "    merged = pd.merge(merged, df_metabolic, on=\"SEQN\", how=\"left\")\n",
    "    \n",
    "    return merged\n",
    "\n",
    "# Execute\n",
    "df = merge_nhanes_data()\n",
    "print(f\"Success! Merged Shape: {df.shape}\")\n",
    "print(df[['SEQN', 'RIAGENDR', 'RIDAGEYR']].head()) # Quick check of columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d1513022-dd7e-43e0-ad5b-a26771dcf74a",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
