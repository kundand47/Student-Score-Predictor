{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "f7b48cd2",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import pandas as pd\n",
    "\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "16eb72e6",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>gender</th>\n",
       "      <th>race/ethnicity</th>\n",
       "      <th>parental level of education</th>\n",
       "      <th>lunch</th>\n",
       "      <th>test preparation course</th>\n",
       "      <th>math score</th>\n",
       "      <th>reading score</th>\n",
       "      <th>writing score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>female</td>\n",
       "      <td>group B</td>\n",
       "      <td>bachelor's degree</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>72</td>\n",
       "      <td>72</td>\n",
       "      <td>74</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>female</td>\n",
       "      <td>group C</td>\n",
       "      <td>some college</td>\n",
       "      <td>standard</td>\n",
       "      <td>completed</td>\n",
       "      <td>69</td>\n",
       "      <td>90</td>\n",
       "      <td>88</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>female</td>\n",
       "      <td>group B</td>\n",
       "      <td>master's degree</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>90</td>\n",
       "      <td>95</td>\n",
       "      <td>93</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>male</td>\n",
       "      <td>group A</td>\n",
       "      <td>associate's degree</td>\n",
       "      <td>free/reduced</td>\n",
       "      <td>none</td>\n",
       "      <td>47</td>\n",
       "      <td>57</td>\n",
       "      <td>44</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>male</td>\n",
       "      <td>group C</td>\n",
       "      <td>some college</td>\n",
       "      <td>standard</td>\n",
       "      <td>none</td>\n",
       "      <td>76</td>\n",
       "      <td>78</td>\n",
       "      <td>75</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "   gender race/ethnicity parental level of education         lunch  \\\n",
       "0  female        group B           bachelor's degree      standard   \n",
       "1  female        group C                some college      standard   \n",
       "2  female        group B             master's degree      standard   \n",
       "3    male        group A          associate's degree  free/reduced   \n",
       "4    male        group C                some college      standard   \n",
       "\n",
       "  test preparation course  math score  reading score  writing score  \n",
       "0                    none          72             72             74  \n",
       "1               completed          69             90             88  \n",
       "2                    none          90             95             93  \n",
       "3                    none          47             57             44  \n",
       "4                    none          76             78             75  "
      ]
     },
     "execution_count": 20,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df = pd.read_csv('data/stud.csv')\n",
    "\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "627215f7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(1000, 8)"
      ]
     },
     "execution_count": 21,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.shape\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "f2789626",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.DataFrame'>\n",
      "RangeIndex: 1000 entries, 0 to 999\n",
      "Data columns (total 8 columns):\n",
      " #   Column                       Non-Null Count  Dtype\n",
      "---  ------                       --------------  -----\n",
      " 0   gender                       1000 non-null   str  \n",
      " 1   race/ethnicity               1000 non-null   str  \n",
      " 2   parental level of education  1000 non-null   str  \n",
      " 3   lunch                        1000 non-null   str  \n",
      " 4   test preparation course      1000 non-null   str  \n",
      " 5   math score                   1000 non-null   int64\n",
      " 6   reading score                1000 non-null   int64\n",
      " 7   writing score                1000 non-null   int64\n",
      "dtypes: int64(3), str(5)\n",
      "memory usage: 62.6 KB\n"
     ]
    }
   ],
   "source": [
    "df.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 23,
   "id": "c2404c43",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>math score</th>\n",
       "      <th>reading score</th>\n",
       "      <th>writing score</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>count</th>\n",
       "      <td>1000.00000</td>\n",
       "      <td>1000.000000</td>\n",
       "      <td>1000.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>mean</th>\n",
       "      <td>66.08900</td>\n",
       "      <td>69.169000</td>\n",
       "      <td>68.054000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>std</th>\n",
       "      <td>15.16308</td>\n",
       "      <td>14.600192</td>\n",
       "      <td>15.195657</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>min</th>\n",
       "      <td>0.00000</td>\n",
       "      <td>17.000000</td>\n",
       "      <td>10.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25%</th>\n",
       "      <td>57.00000</td>\n",
       "      <td>59.000000</td>\n",
       "      <td>57.750000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>50%</th>\n",
       "      <td>66.00000</td>\n",
       "      <td>70.000000</td>\n",
       "      <td>69.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>75%</th>\n",
       "      <td>77.00000</td>\n",
       "      <td>79.000000</td>\n",
       "      <td>79.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>max</th>\n",
       "      <td>100.00000</td>\n",
       "      <td>100.000000</td>\n",
       "      <td>100.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "       math score  reading score  writing score\n",
       "count  1000.00000    1000.000000    1000.000000\n",
       "mean     66.08900      69.169000      68.054000\n",
       "std      15.16308      14.600192      15.195657\n",
       "min       0.00000      17.000000      10.000000\n",
       "25%      57.00000      59.000000      57.750000\n",
       "50%      66.00000      70.000000      69.000000\n",
       "75%      77.00000      79.000000      79.000000\n",
       "max     100.00000     100.000000     100.000000"
      ]
     },
     "execution_count": 23,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.describe()\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "id": "9a107d33",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "gender                         0\n",
       "race/ethnicity                 0\n",
       "parental level of education    0\n",
       "lunch                          0\n",
       "test preparation course        0\n",
       "math score                     0\n",
       "reading score                  0\n",
       "writing score                  0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 24,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.isnull().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 26,
   "id": "3ba1b050",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.int64(0)"
      ]
     },
     "execution_count": 26,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.duplicated().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "f63ff1bf",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "/tmp/ipykernel_12943/3732952691.py:1: Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.\n",
      "See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.\n",
      "  df.select_dtypes(include='object').columns\n"
     ]
    },
    {
     "data": {
      "text/plain": [
       "Index(['gender', 'race/ethnicity', 'parental level of education', 'lunch',\n",
       "       'test preparation course'],\n",
       "      dtype='str')"
      ]
     },
     "execution_count": 27,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.select_dtypes(include='object').columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "966bc56a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "gender\n",
      "female    518\n",
      "male      482\n",
      "Name: count, dtype: int64\n",
      "race/ethnicity\n",
      "group C    319\n",
      "group D    262\n",
      "group B    190\n",
      "group E    140\n",
      "group A     89\n",
      "Name: count, dtype: int64\n",
      "parental level of education\n",
      "some college          226\n",
      "associate's degree    222\n",
      "high school           196\n",
      "some high school      179\n",
      "bachelor's degree     118\n",
      "master's degree        59\n",
      "Name: count, dtype: int64\n",
      "lunch\n",
      "standard        645\n",
      "free/reduced    355\n",
      "Name: count, dtype: int64\n",
      "test preparation course\n",
      "none         642\n",
      "completed    358\n",
      "Name: count, dtype: int64\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "/tmp/ipykernel_12943/1211448326.py:1: Pandas4Warning: For backward compatibility, 'str' dtypes are included by select_dtypes when 'object' dtype is specified. This behavior is deprecated and will be removed in a future version. Explicitly pass 'str' to `include` to select them, or to `exclude` to remove them and silence this warning.\n",
      "See https://pandas.pydata.org/docs/dev/user_guide/migration.html#string-migration-select-dtypes for details on how to write code that works with pandas 2 and 3.\n",
      "  for col in df.select_dtypes(include='object').columns:\n"
     ]
    }
   ],
   "source": [
    "for col in df.select_dtypes(include='object').columns:\n",
    "    print(df[col].value_counts())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "56b1a6de",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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7t27XeczMzNFYGCgmDlzZqPc8+bNc+UuKioSVqtVpKamil69egm9Xu9qf+DAAaFSqcTf//73S34/qampIj09vdnz69evFwDESy+95Dqm0+nEfffd53r84YcfCplMJs6ePdvguRs2bBB2u931OCQkRCxYsKDJ19FoNCI2NlZ8/fXXrmP17+1vX+/i9kuWLHEdy8vLEzqdTkycONF1rKysTAAQb775ZqPX7Nu3r5g0aVKDY5fK+Nsc1dXVQqfTiSFDhgiDweA6/tprrwkAYtmyZQ3yxsfHi++++851bN++fQKAePvtt5t8PaL2wB4eonZw9913IycnBzt27IDD4cCiRYswd+5cKJXNjyobjUasX78eH3zwAd555x1s3LgRYWFh+Omnn1r8ukajEU888YTrddRqNW677Tbs378ftbW1l3zuSy+9hM8++wxVVVW49dZbERsbi6SkJDz44IMoKChwtbNYLHj33XcxY8YM3HjjjQ2uMXDgQISHh8NkMuHzzz/HrFmzGgxh9ezZE/fffz+WL1+OoqKiBrkff/xxV+6YmBisXLkSJ06cwKuvvoqIiAhX2/79+2P69On46KOPWvy+NKX+zrOqqqpm29T3Vv22p2LixImQy1v+cRoVFYXbb7/d9TgmJuaS7XU6HW699VbX48TERDzyyCP44YcfcObMmRa/7pVatmwZSkpK8OKLLyIoKMh1/IknnkBsbCzee++9Bu0TEhIwc+ZM1+NBgwYhLS0NW7dudXtWouZwDg9ROxg4cCB69+6Nzz//HBaLBXl5ebj77rubbb9hwwbMmTMHYWFhGD58OEJDQyGXy+FwOFBaWtri1/Xz82s0KTouLg4AUFBQgO7duzf7XJlMhrvvvht33303rFYrsrKysGbNGrz55ptYsmQJMjIy0KlTJ2RnZ6O2thZDhgxp9lqnTp2C1WpF//79G53r378/hBDIzMxEbGwsAEChUDQaNvvll18AAIcOHUJ+fj6EEK7htoqKCpw8eRIOh6NVhcfFampqAKDBL/Tfmj17Nt555x3069cPU6ZMwbXXXovx48e3eg5R/Zyflurbt2+zx44ePYrOnTu36nqtlZmZCQCN/vxUKhV69eqFw4cPNzjeq1evRteIi4trUCgTtTcWPETtZN68eXj55ZdRXl6OQYMGNflLAQDsdjvmzZuH/v37Y8OGDQ1+gX/zzTdNzqlpjlarbTRpuL7XxGq1tvg6arUaffv2dX3deOONeO+99/DXv/7VNWfoUr1Vl2pTf+ziuUehoaFQKBQN2tXV1QEAioqKGsz5AYD09HSkp6dfVcFz9OhR17Wak5iYiOPHj2Pp0qXYsmUL3nzzTfz+97/H5MmTsWzZMvj7+7fotS7uoWqJ374XwK/vW/3cpfo2Tc1lutq5M5f78/vtvLHfTpqvb9eanzmitsaCh6idzJ07F08//TRWrFjRaAjgYoWFhSgpKcHChQsb/PIuLi5GUVERevfu7Tp2pb/cW+LcuXNISEhodLy+ZyE/Px8A0LVrV6jVahw6dKjZa3Xp0gUKhQJZWVmNzh07dgwA0K1bt0vmqe9FueuuuzB8+PCWfRMt5HA48MUXXyA4OBgTJky4ZNvg4GDcf//9uP/++wE472iaP38+Fi1ahN/97ncA2v7P5fjx442O1b+X9e9bWFgY/P39G/UAms1mnD17tlEvUGsy1r9GVlYWoqKiXMeFEMjKyrrsnx2RJ+AcHqJ2otPpXD0Cd9xxR7PtYmJioNFocOTIEdcxIQReeOGFRsMt0dHRMBqNMJvNbZ53xIgRrruHLrZ06VIAwLBhwwA4e5HmzZuHxYsXu4ad6p07dw4GgwHBwcGYPn06vvrqK+Tm5rrOl5SU4KOPPsKoUaPQpUuXS+aZNWsWYmJi8Nxzz8FisTQ4Z7PZkJGRcSXfJqxWKx555BFkZGTgjTfeQFhYWLNtDx8+3Oi1R44cCQAN/gyio6Nx/vz5K8rTlMzMTOzcudP12GAw4N///jcGDhzYYDhtyJAhWLduXYMel3/84x/QaDSNrtmajDNnzkRgYCDeeOONBtf+3//+h9zc3GbvNiTyJOzhIWpHLVmwT6VS4eWXX8bChQthMpnQo0cPbNmyBaNHj270r/Rp06bhpZdewu23345Ro0ZBoVA0uQ7PlUhNTcXEiRMxatQojBs3DkII7NmzB+vXr8ctt9zSYHXnf/zjHzh37hyuueYa3HHHHejatSuys7Oxe/du7NixAwDw3nvvYeLEiRgyZAjuvPNOqFQqfPnllwgJCcGiRYsumycoKAhr167FzJkzkZaWhunTpyMqKgqnT5/Gjz/+iLvuuqvJOUIXO3/+vGvdGaPRiNOnT2PdunVQKBT48ssvMXv27Es+/6effsK0adMwbtw4dO3aFTU1Nfj666/Rp08fzJs3z9VuxowZeOedd/DUU08hNja2wRo3V2LOnDn485//jG7duiEsLAzffPMNqqursWrVqgbt/vznP+O6667D2LFjMXHiRGRkZGDAgAFNzvFpTcaoqCj873//w+zZszFy5EhMnjwZZ86cwf/+9z/cc889rt4uIk/GgofITYYOHYrf//73CA0NvWS722+/vdEci6eeegrXXHMNtmzZApvNhldeeQWjRo1CYGAggoODXe369OmDffv2Ye3atSgoKIDD4XD9C3zChAlN3v2TlpaG3//+94iMjLxkro0bNyI/Px9btmzB6dOnYTKZMGnSJLz22msNFkAEnL0869atw44dO7B161YYjUaMHz8e77//vmtei06nwy+//IJVq1bhl19+gRACb775JmbMmNGgB6K53AAwYMAAnDx5EmvXrkVGRgZqamowbNgwvPTSS5ddTHHevHkoKSlBbm4u5HI5AgIC0K9fP9xzzz0YPnx4k0M8v91i4cEHH8SsWbOwdu1anDx5EoGBgXjvvfcwefLkBs9/9dVX0b9/fxw8eBBnz55tMPfl0UcfxYgRI5rM2NSWDvXt33rrLSxevBjHjx/HI488gtmzZyM8PLxB21GjRuHQoUP47rvvYDab8eijj+Laa6+FWq1u8HNzuYxN5bjpppuQk5OD7777DmfPnkXXrl2xc+dOV0/f5b6/GTNmwGAwNPl9E7UHbh5KREREPo9zeIiIiMjnseAhIiIin8eCh4iIiHweCx4iIiLyeSx4iIiIyOex4CEiIiKfx3V44FxWvrCwEEFBQY32HSIiIiLPJIRAdXU14uLiLrtdCgseOPcuSkxMlDoGERERXYH8/Pwm9/67GAsewLU/UX5+fqPVSImIiMgzGQwGJCYmNtpnsCkseADXMFZwcDALHiIiIi/TkukonLRMREREPo8FDxEREfk8FjxERETk81jwEBERkc9jwUNEREQ+jwUPERER+TwWPEREROTzWPAQERGRz2PBQ0RERD6PBQ8RERH5PBY8RERE5PNY8BAREZHPY8FDREREPo+7pRMR+bC8vDzo9fqrvk5kZCSSkpLaIBGRNFjwEBH5qLy8PPRIS4PJaLzqa/kHBOB4VhaLHvJaLHiIiHyUXq+HyWjEnKfehC4p5YqvU5KXgy/feBJ6vZ4FD3ktFjxERD5OqeuKUnUsSqrNsNoc8FMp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",
      "text/plain": [
       "<Figure size 640x480 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "sns.histplot(df['math score'], kde=True)\n",
    "\n",
    "plt.title('Math Score Distribution')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 30,
   "id": "201a3e0a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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m30RERGVODLdUqpSqWBjY6Oz6UsqKleujAoVKuDw4cNimSAIOHz4MJo0afLScI2NjWFmZobo6GicOXMGnTp10tk/btw4LFu2DHv27EH9+vVferzU1FQ8ePDghQnN8yQlFVWrVsWFCxfQv39/9O7dG3Z2dvjyyy9x7tw5uLi4SDkkERFRqTdq1Cj8+uuvOH36NNRqNWbMmIGkpCQMHjxYrDNs2DCdyZzz5s0T7+64desW+vbtixYtWqBbt25inc8//xxLly7Fnj170KBBg3znTU1NxfDhwxETEwMgb9Jov379YGVlhR49ehQ6fknDH4MHD8bvv/+OsWPHSmlORERU7Mk1/GGICRMm4OHDh2jRogVycnJQuXJlbNq0CVWqVBHrPHnyBMnJyeLrli1bYsiQITh//jwUCgV69+6N77//XryZIj4+HrNnz4aZmRnatm2rc77ffvsN77//PqytreHj44N27dohLi4OCoUCLVq0wOHDh/NNHH0RhSBhtSoLCwskJSXluxXlVbw3+oZsx6KSb9CvHYs6BCpmWszu9PJKVGpYf/r9az/Hk5PbZDmOdaMOBrfRaDTIyMjQe/NDWloaNBoNbG1tdcozMjJgZmaW785MrVZb4K2h1tbW+YZiMjMzYW5ubnDMgMSeimbNmmHnzp149913JZ2UiIiICmZkZFTg3ZRWVlZ6y59dq+JZSqXSoAWtpCYUgMSkolGjRujbty8++ugjeHp6wtTUVGf/s2M/REREJRIfKGYwSUnFypUr4eTkhC1btmDLli359jOpICKiks6Q1TApj6Sk4unsUCIiorcWeyoMxneMiIiIZCGppwLIu6Xlzz//xJUrVyAIAjw9PdG/f38u001ERG8FARz+MJSkpOL8+fNo27YtNBoN6tWrB4VCgbCwMMyYMQO7du3SeUAJERFRSVQU61SUdJLesTFjxqBjx46Ii4vDnj17sHv3bsTFxaFjx44YM2aMzCESERFRSSCppyIiIgJr1qzRWfzKzMwMoaGhcHV1lS04IiKiIsOeCoNJesfMzc31rs716NGjV1o0g4iIqLgQFApZttJEUlLx7rvvok+fPjh27BjUajXUajUiIiLQt29frrJJRERUSklKKn788Ue4urrCz88PZmZmMDMzQ9OmTeHm5oYff/xR5hCJiIjePEGhlGUrTSTNqbC1tcX69etx/fp1XL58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4MGDZQmOiIioqPCBYoaTlFSsXLkS9vb2WLNmjd79TCqIiKikk2uditJEUlIRExMjcxhERERU0r3S4ldERERvKw5/GK7QScWPP/4IABgzZoz4c0HGjBnzCiEREREVPSYVhit0UvH0KWVjxox56RPLmFQQERGVPoVOKp5dKZOrZhIR0duOPRWG45wKIiIiPXj3h+EKnVTMnDmz0AedOHGipGCIiIiKCy17KgxW6KRi48aN4s+5ubmIjIyESqVClSpVAAC3bt1CdnY2fHx8mFQQERGVQoVOKo4dOyb+/OWXX8LV1RULFiyAk5MTAODhw4cYOnQoatasKX+UREREbxjnVBhO0qPPV65cifnz54sJBZD3PPf58+dj1apVsgVHRERUVARBIctWmkhKKh48eID09PR85WlpaXjw4MErB0VEREQlj6SkIigoCB988AFOnz4NrVYLrVaL06dP48MPP0S7du3kjpGIiOiNE6CQZStNJCUVixYtgqOjI3x8fKBSqaBSqeDj4wMnJycsXLhQ7hiJiIjeOA5/GE7SOhVlypTBli1bcO3aNVy5cgUA4OnpierVq8saHBEREZUcr7T4VY0aNVCjRg25YiEiIio2StvQhRxeKanIyMhAbGwscnNzdcq9vLxeKSgiIqKiVtqGLuQgKal48OABBg4ciG3btundLwjCKwVFREREJY+kiZpjx46FsbGxOJ/i1q1bWLNmDSpXroy5c+fKGiAREVFR0Mq0lSaSeir27t2LkydPwsXFBQBQuXJluLm5oUKFCvjkk08wevRoWYMkIiJ60zj8YThJPRUJCQmoXLkyAMDOzg4PHz4EADRo0ADXr1+XLzoiIqIiwnUqDCcpqQAAhSLvjapbty6WLFkCjUaD5cuXo2LFirIFR0RERCWHpOGP1q1biz9PmzYNnTt3xuTJk6FUKvHHH3/IFhwREVFR4fCH4SQlFXv27BF/DgwMRExMDC5cuIBq1aqhUqVKsgVHRERUVErb0IUcXmmdiqccHR0RGBgox6GIiIiohJI8p+L48eMYNmwYgoKCxLIlS5YgLS1NlsCIiIiKklaQZytNJCUV//zzD1q2bIn09HTs2rVLLL979y5++OEH2YIjIiIqKrz7w3CSkoopU6Zg+fLlWLZsmU55jx49sGTJElkCIyIiopJF0pyKqKgotGvXDsB/t5YCQIUKFXD37l15IiMiIipCvPvDcJJ6Kuzt7REbGwtAN6k4fPiwuCgWERFRSSYI8myliaSkom/fvhg+fDhiYmIAAJmZmdi0aRMGDx6MDz/8UM74iIiIqISQlFRMnz4d5cuXR5UqVaDVamFlZYXg4GAEBgZi0qRJcsdIRET0xmmhkGUrTSTNqVCpVFixYgWmT5+OyMhIaLVa1K9fHzVq1JA7PiIioiLBORWGk5RUlClTBomJiXB3d4e7u7vcMRERERW50jYfQg6SkgpBEJCUlAQHBwe54yEiIir1zp8/j4SEBHh5eaFcuXIvrZ+Tk4MLFy4gOTkZbm5uqFq1qs7+bdu2QavV5mtXpUoV1K5dGwBw7tw5xMXF6ey3s7ODv79/oeOWlFR88MEH+PbbbxEaGgqlUvKinERERMVWUSxclZKSgs6dO+PKlSuoVq0azp49i6+//hqff/55gW0OHTqEXr16wdLSEpUrV0ZkZCR8fX2xfv16WFhYAAAWLFgAjUYjtklPT0d4eDj+97//iUnFnDlzsGfPHnh7e4v1qlev/vqTiosXL2Lv3r1YtWoVatWqBVNTU539W7ZskXJYIiKiYqMoltieOHEiHjx4gOvXr8POzg5btmxB586dERAQgMaNG+ttM2LECDRv3hyrV68GANy7dw81a9bEggULMHbsWADApk2bdNosWLAAhw4dQr9+/XTKAwMDsXz5csnxS0oqvLy84OXlJfmkREREpEuj0WDFihWYOnUq7OzsAACdOnWCp6cnli1bVmBS8eTJE3h6eoqvy5cvDycnJzx58qTAcy1evBjt27dHxYoVdcpTU1Oxd+9eODg4wMPDA2ZmZgZdg6Sk4scff5TSjIiIqMSQ6+6P7OxsZGdn65SpVCqoVCqdslu3buHJkyeoV6+eTrm3tzfOnTtX4PFnz56NsWPHwtraGpUrV8bWrVthZ2eHYcOG6a1/4cIFnDx5Ml/vBQCEh4cjJSUFcXFxSE9Px2+//YauXbsW9lKlP6WUiIjobSbXipqhoaGwtbXV2UJDQ/OdLzk5GQDy3QTh6Ogo7tOnfv368PDwwPz58zF//nxs374d7777boE3UyxevBgVKlRAx44ddcp79uyJu3fv4sCBA4iOjsaQIUPQt29fREdHF/o9Y1JBRET0GoWEhCAlJUVnCwkJyVfv6fzEjIwMnfKMjIx8cxefys3NRdu2bVGpUiVcv34d+/fvx9mzZ/Hbb7/hf//7X776OTk5WL58OQYMGAAjIyOdfe3bt4eVlRWAvEdwTJ06FUqlEtu3by/0tTKpICIi0kOuFTVVKhVsbGx0tueHPgDAzc0NCoUCd+7c0SmPi4tDlSpV9MYYExOD6OhofPjhh+KzuMqVK4egoCDs3LkzX/0NGzYgKSkJgwYNeun1GxkZwcbGBvfv3y/M2wWASQUREZFeb/qBYjY2NvDz88P69evFsocPH+LAgQPik8EB4OzZszh8+DCAvARCoVDkG6K4ceMGKlSokO8cixcvRps2bfIlKbm5uUhNTdUpi4yMxL1799CgQYNCX4OkiZpEREQkv2+//RatW7fG6NGj4ePjg/nz58PDw0Pn1s/Zs2cjKioKp06dgpWVFYYPH47PP/8cjx49gpubG7Zu3Yrjx4/j4MGDOse+ffs29u7dK956+qzs7Gw0adIEPXv2hIeHB2JiYvD9998jKCgI7777bqHjZ08FERGRHoKgkGUzhL+/PyIiIpCTk4PNmzejc+fOOHDggM6civr166N58+bi63nz5mHBggWIjo7GunXr4OzsjIsXL8LPz0/n2GfPnkVwcLDeJMHS0hJHjhyBmZkZNmzYgNjYWPz888/Yvn17vrkXL6IQhOKxuvl7o28UdQhUjAz6tePLK1Gp0mJ2p6IOgYoR60+/f+3n2HhS8/JKhRDcqPB/lEs6Dn8QERHpUTy+cpcsHP4gIiIiWbCngoiISI+ieKBYScekgoiISI+ieKBYScfhDyIiIpIFeyqIiIj04ERNwxWbpCLhVnxRh0DFCG8fpOcdHL+lqEOgYqTjG7illEmF4Tj8QURERLIoNj0VRERExYnWwNUwiUkFERGRXhz+MByHP4iIiEgW7KkgIiLSgz0VhmNSQUREpAcXvzIckwoiIiI9DH1sOXFOBREREcmEPRVERER6cE6F4ZhUEBER6cE5FYbj8AcRERHJgj0VREREenD4w3BMKoiIiPRgUmE4Dn8QERGRLNhTQUREpAcnahqOSQUREZEeHP4wnOThj9WrV+Odd95B1apVxbIZM2YgISFBlsCIiIioZJGUVCxatAijR49G8+bNcfPmTbHcwcEB//vf/2QLjoiIqKhotfJspYmkpOKHH37AunXr8NVXX+mUd+jQAWvWrJElMCIioqIkCPJspYmkORW3bt1Co0aNAAAKxX8PXLG3t0dSUpI8kRERERWh0pYQyEFST0XFihVx6dIlALpJxdatW1GtWjV5IiMiIqISRVJSMWzYMAwYMAB79uyBQqHApUuX8P3332PYsGEYMWKE3DESERG9cVpBnq00kTT88dlnn+HJkyd49913odFo4OXlBXNzc0yYMAHDhw+XO0YiIqI3TpBt/EPx8ipvCUlJRUpKCqZNm4aQkBBcuXIFWq0WHh4esLCwkDs+IiIiKiEkJRUODg7QarUwMzND/fr15Y6JiIioyHGipuEkzakoV64c7t27J3csRERExQbXqTCcpKRi1KhR+Oyzz5Camip3PERERFRCSRr++OOPP3D9+nWsW7cOlSpVgqmpqc7+qKgoWYIjIiIqKhz+MJykpGL06NFyx0FERFSsFNXtoE+ePME///yDhIQEeHt7IzAw8KVt4uLisG/fPiQnJ8PNzQ3t27fX+cK/detWXLhwQadN+fLl0b9//1c+97MkJRUjR46U0oyIiIhe4Pbt22jRogWcnZ1Rr149fPPNN+jYsSOWLl1aYJvly5dj8ODBaN++PVxcXLBo0SKMGzcOhw8fRvny5QEAYWFhOHXqFDp16iS2s7KyeuVzP++VH32ekZEBALydlIiI3ipFMfwxfvx4VKxYEQcPHoSxsTFGjBiBBg0aoEePHujQoYPeNlOnTsWQIUPw008/Acj7u+zm5obFixdj8uTJYj1vb2/MnDlT1nM/T9JETUEQ8Ouvv8LNzQ2WlpawtLSEm5sbfv31VxkXCyEiIio6glaQZSus7OxsbN68GR999BGMjfO+83t7e6Nx48YICwsrsJ25uTlUKpX42sTEBMbGxrC0tNSpFxsbi7lz5+Kvv/5CdHS0LOd+nqSeilmzZiE0NBRjxoyBr68vFAoFIiIiMHHiRKSmpuKLL76QclgiIqJiQ645FdnZ2cjOztYpU6lUOokAANy8eRM5OTmoWbOmTnnNmjVx5cqVAo+/ePFifPLJJxg0aBAqV66M8PBwtGnTBp988olOvZSUFFy7dg2xsbEYPHgwpk+fjgkTJrzSuZ8nKamYP38+Vq1ahfbt24tlQUFBaNKkCT755BMmFURERP8KDQ3FtGnTdMqmTJmCqVOn6pSlpaUBAGxtbXXK7ezsxH36ZGVlISMjA4mJibCwsMCjR49QtmxZqNVqmJubAwDGjRuHunXrim1WrFiBfv36oXXr1vDx8ZF87udJGv64f/8+mjVrlq+8WbNmXBSLiIjeCoIgzxYSEoKUlBSdLSQkJN/5ng5XPL8GVEpKSr6hjKeysrLQrVs39O7dG5s3b8a8efMQGRmJc+fO6cyneDahAIC+ffvC1tYW+/fvl3xufSQlFdWqVdM7xrJmzRo++pyIiN4KWq0gy6ZSqWBjY6OzPT/0AQDu7u4wNjbGjRs3dMpv3LiBGjVq6I0xLi4ODx8+RMuWLcUyU1NTNG3aFJGRkS+8PiMjI7EXQsq59ZGUVEyZMgWffPIJ3n//fcyaNQuzZs1Ct27dMGzYMEyZMkXKIYmIiEo1MzMztGvXDn/99Re0/67vffXqVUREROC9994T623ZsgV//vknAMDFxQWmpqaIiIgQ92s0Gpw6dQrVq1cHkDen4+rVqzrn2rx5Mx4+fIiAgACDzv0ykuZU9OzZE5UqVcJ3332HRYsWQaFQwNPTEwcPHkTTpk2lHJKIiKhYKYqbGb///nv4+/ujbdu2qF+/PlavXo0uXbogODhYrLN69WpERUWhf//+UKlUmDVrFiZMmIBLly7Bzc0NO3fuREJCAv7v//7v3+sQ0Lt3b7i7u8PDwwMxMTFYu3Ytxo0bp9PDUZhzv4xCKCb3gPp3PlDUIVAxsr3N5qIOgYqZg+O3FHUIVIx0VF99eaVX9M1qjSzHmdTLyKD6iYmJWLNmDRITE+Ht7Y3g4GAoFApx/9N9zy5EeenSJezbtw+PHz+Gm5sbunbtCmtra3G/RqPB9u3bcfbsWTg6OqJ58+bw8vIy+NwvIympEAQBt27dgru7u075zZs3UaVKFYMCeIpJBT2LSQU9j0kFPettTipKMklzKubMmYP58+fnK//555/FFb2IiIhKMq0gyLKVJpKSip9++gmffvppvvJPP/0U8+bNe+WgiIiIipqglWcrTSQlFQkJCTAzM8tXbmZmhvj4+FcOioiIiEoeSUlFgwYNsHDhwnzlCxYsQP369V85KCIioqImCIIsW2ki6ZbS6dOno23btjh69ChatGgBQRBw8OBB7NmzBzt37pQ7RiIiojdOW8qGLuQgqaeiZcuWOHjwIExMTDB//nz8+uuvMDU1xcGDB9GqVSu5YyQiInrj2FNhOEk9FQDg5+eHTZs2yRkLERERlWCSJ2r+/PPP4uuFCxeiWrVqCAoK4gPFiIjoraAV5NlKE0lJxfjx4+Ho6AgAuHfvHj799FMMGDAApqamGDdunKwBEhERFQVBK8iylSaShj927NghLnK1Y8cOtG7dGpMmTcLdu3fh7e0tZ3xERERUQkhKKnJycpCdnQ0A2LNnD9q0aQMg73nsOTk58kVHRERURErZHEtZSEoqmjdvjmHDhiEwMBAbNmzA119/DQA4duwY/Pz8ZA2QiIioKGhL2dCFHCTNqZg/fz7UajV+//13zJkzB1WrVgUA/PLLL+KjVomIiKh0kdRT4eLign/++SdfOW8xLRwjIwU0GsMyYCMloOFCLG8HpdLwVXUUSv0PEVAaAUbPPQFREIBctfT4qNhSmptByNVAUPPf900obWtMyEHyOhVkuMb17fHpkGqoVN4cT9JzsXbTHSxbG/vCNgN7u6JzUHnY2ZggR61FxMkk/LjwBpJT+UulpDGp3wKmDVtBYWYJITUJ2Yc2I/fmpQLrK8ytoGreGcZVPAETFbRJ95EdvgGau7fEOqZ+7WDaIADIzRXLhPQUpC/79rVeC705ChMTlO8WBNehveHg3xAxvyzHpU+nF3VYpUJpexiYHJhUvCGVK5gjdLIX/lgVg7Wb7qCOhy1m/p8XklPU2LxT/9oe77Yrjz7dKuPzqRdw5mIKnMuoMOsrL3w+ojomhV5+w1dAr8K4ZgOomnZA5tal0MRdh0mdpjDr0B8Zq+dA+1D/v79Zh35QGBkjfcX3EDJSYVK7Cczf/Rjpy7+D8OSxWE9zJxqZGxa8qUuhN8zWpzbKdmyJq1/9iFqh44s6HKIXkjSnggwX3KECEh5mYfm6OOSoBUSeT8aOfQ/Q492KBbap4mKJmNgMnLmYAgB4kJiNIycewd3V8k2FTTIxrd8cudfOQBMTBWg0UJ89BO3jBJjU89dbX2FuBeNKVZF9cjeEtGRAq4X6QgS0qUkwqdtUTwP+r/y2Sj52Fmc//AxJh04WdSiljlYQZNlKE/4mekO8atrg3L/JwVNnLiTDrbIlLC2M9LbZczABlSqYo2UzJ9jaGMOjujVa+ZfFP7vuv4mQSS5GRlCWqYjc+Js6xZo7N2BUzlVvE+HffleFUvezoTAyglF53TZGFdxhNSIUVsP+B/OuQ6F0Ki9j8ESlF5/9YTgOf7wh9nYmOHNRdx7E45S81/a2pkjPyMzX5mJUKn5dehNffeYBhVIBYyMFduy7jzUb495IzCQPhZklFEojCJlpOuVCZhoUFlb6G2VlIPf2VZj6toP2STKEtBSYePlCYeuo801ASH6IzC1LoIm7AYWZBVTNu8Ci2/C8IZL01Nd3UUSlAG8pNZykngonJ6cCt4oVK6J58+ZYsmRJge2zs7ORmpqqs2k1b/+iWQqFQue18t+XAvR/cDu+Uw4jBrjjs6kX0LLrQfQYfBxVXC3xf595vO5Q6bV47n83hfKFq+tk7lgOzd2bMG//ISz6fgaFtT3Ul09CeObOEfWl49DcvgpoNRAyniBrz2oIggATj4av6yKIiAokKakYNWoUMjMz0bNnT3z77beYNWsWevTogYyMDPTr1w++vr4YPXo0fv/9d73tQ0NDYWtrq7PdubHilS6kuHuYlAN7OxOdMns7E2i1ApIe60+o3m1XHnsPJ+L0+WQIAnD3QRb+WhuLNi3KwtqKnUwlhZCZBkGTC+VzvRIKcysI6U8KbpiVgez965H+ZyjSF01F9t61UNo6Qkh5VHAbjQZC6iMobB1lip6o9BIEebbSRNJfpvDwcKxcuRLvvvuuWDZw4EC0adMG8+bNw/79+9G4cWNMmzYNgwcPztc+JCQk34PH2vU6LiWUEuP85RS8E1BWp6yRtz1u3EpDZlbeN0+lElCZKsXXarUAE2Pd3g0TEyW0WgG5ubzXqcTQaqF5EAejytWhvvTf59zYpTpyb1/7r57SKO9DUMAaEwprOxhVqIKsvWEFn8vEFEq7Msi9ybuDiF5VaXsYmBwk9VRERkaiVatW+crbtGmD06dPAwCCgoIQExOjt71KpYKNjY3OpjQylRJKibF+611YWRpj5KCqcC6jwjsBZdE20BnL1/03P6JZY0fsDmuOcmVVAIC9hxLQqnlZvBNQFna2JvCqZYOBvV0RcSpJTDyoZMg5tQ/G1erC2LMRFFZ2MG3aAQorO+ScOyTWUTXtAMt+E8XXJt7NYVzLBwoLayidXWDeaQA0d28hNypSrGPedSiMXGrm1XGqAPMO/fLuFLn0difppY2RpQWMLC2gUCqhMDGGkaUFlGaqog6LKB9JPRU2NjbYsmULevfurVO+efNm2NjYAADi4+PF5bsJSHiYjTGTz2P4QHcs+dEHSck5mP3rdew7nCjW0WgEZGRqxO6y9VvvQqsV0PPdShj9cVWkpKpx9FQS/lgVUzQXQZJpbl1G1u7VMG3YEkr/ztA+TkDmxoUQkh+KdQRNLpD731CY+sopqJp1hKpZR0CdA/X1c8g5uUenPzX76DaYNmoDI+fKgDobmnu3kb5qDidpvkWMLMzR5s5h8bWVR1VU7N0ZaVeicaRp9yKM7O1X2m4HlYNCkHC/yy+//IIxY8age/fuaNiwIQRBQGRkJMLCwvDjjz9i+PDhGDx4MAICAvDhhx8W6pj+nQ8YHDy9vba32VzUIVAxc3D8lqIOgYqRjuqrr/0cI39IeXmlQvh5nK0sxykJJPVUDB8+HDVq1MDcuXMxf/58KBQK1KpVC9u2bRMfg17QJE0iIiJ6O0m+haBNmzZiAkFERPS24URNw/G+RCIiIj2YUxhO0t0fMTEx6Ny5MxwcHKBQKPJtREREVPpI6qkYNGgQtFotFixYAHt7e7ljIiIiKnIc/jCcpKTi+PHjiI6OhrOzs9zxEBERFQul7WFgcpCUVJQvz6cgEhHR240PFDOcpDkVH3/8MUJCQpCdnS13PERERFRCSeqp+P3333H9+nWsWbMGlSpVyjc5MyoqSpbgiIiIigqHPwwnKakYPXq03HEQEREVK5yoaThJScXIkSPljoOIiIgAXLlyBX/88QcSEhLg7e2NoUOHwtzc/IVtduzYgZ07dyI5ORlubm7o378/3NzcxP05OTlYvXo1jh07BlNTUwQEBCA4OFhnpOHXX3/FgQO6j8yoWrUqvvnmm0LHLmlOBRER0dtO0AqybIY4efIkfHx8kJiYiEaNGmHJkiVo1aoVcnNzC2wzZcoUdO/eHXZ2dmjRogUuXLgALy8vXLx4EQCQnZ0NDw8P7Nu3D15eXqhQoQKGDRuGDz74QOc4x48fR3x8PIKDg8UtICDAoPgL3VNRqVIlAMCdO3fEnwty584dg4IgIiIqboriKaWff/45goKC8McffwAA3nvvPbi6umLFihXo37+/3jZLlizBuHHjMGXKFADARx99BDc3N6xZswZeXl4wMjLCwYMHUbFiRbGNj48P2rRpgy+//BK1a9cWy11dXdGrVy/J8Rc6qZgxY4ben4mIiOjVpaWl4eDBg1i+fLlYVr58ebRo0QJbt24tMKlwd3fH7du3xdePHz9GamoqqlWrBgAwNjbWSSiAvOQBAJKSknTKz507hwEDBsDBwQEBAQHo0qWLQddQ6KTio48+En++f/8+Jk6cqLfezJkzDQqAiIioOJJromZ2dna+JRhUKhVUKpVO2a1btyAIAlxcXHTKXV1dce7cuQKPv3LlSgwZMgQ+Pj6oXLkyzp49iy+//BL9+vUrsM3PP/8MBwcHNGjQQCwzNjZG/fr10bRpU8TGxqJfv37o1KmTTpLzMpLmVISEhEjaR0REVFIIgiDLFhoaCltbW50tNDQ03/mysrIAAFZWVjrlVlZW4j59du7ciRMnTqBjx47o3LkzGjZsiMWLF+v0Xjxr5cqVmDdvHn7//XdYWlqK5d9++y2WLVuGjz/+GNOnT8f27duxYsUK7N69u9DvmawTNa9fvw4nJyc5D0lERFSihYSEICUlRWfT9wXc1tYWQP4hiUePHsHOzk7vsVNTUzFixAhMnz4dX3/9NQYNGoR169bBzs4O//d//5ev/vr16zFgwAAsWLAAXbt21dnn6Oio89rPzw/lypXDiRMnCn2tBt1S+uztKc/+DABarRYPHjwocMyHiIioJJFrmW59Qx36uLu7w9LSEhcvXkSrVq3E8gsXLqBp06Z62yQmJiIrKwseHh465bVq1UJ0dLRO2caNG9G7d2/MmzcPgwcPfmk8giAgLS3NoKePG5RUTJ48GUDeMt1Pf37KxMQEbm5uaNGihSGHJCIiKpbe9OJXxsbG6NmzJxYuXIiBAwfCysoKe/bswfnz5zF//nyx3vz583H37l188803cHNzg4ODA8LCwsTbP5OSkrB3715069ZNbLN582b06tUL8+bNw5AhQ/KdOyMjAzt27MB7770nln377bdIT09Hp06dCn8Nhlzw08zGyckJwcHBhjQlIiIqUYpime5Zs2ahbdu28PT0RM2aNXH06FH83//9H/z9/cU6ERERiIqKwjfffAMjIyMsW7YM/fv3x6FDh+Dq6oqIiAjUqFFDvMX00aNH6N69OxwcHLBv3z7s27dPPNbIkSPh7+8PExMThIWFYeLEiahZsyZiYmJw9+5d/PHHH6hbt26h41cIxWRxc//OB15eiUqN7W02F3UIVMwcHL+lqEOgYqSj+uprP0efifKsubRy5ovXdnqeRqNBREQEEhMTUa9ePbi7u+vsP3bsGFJTU9G2bVuxLC0tDWfOnMHjx4/h5uamkwhkZmZi06ZNes/l5+cn3l4KALGxsTh//jwcHR1Rp06dfJNGX4aLXxEREekhaLVFcl4jIyOdnonn+fr65iuzsrJC8+bN9dY3Nzcv9IJWLi4u+W5pNQQXvyIiItJDromapYmkxa+Cg4MLvL2FiIiISidJTyl1cHCAtoi6hYiIiN6EYjLlsESRtPhVuXLlcO/ePbljISIiKjaK4imlJZ2kpGLUqFH47LPPkJqaKnc8REREVEJJGv74448/cP36daxbtw6VKlWCqampzv6oqChZgiMiIioqpa2XQQ6SkorRo0fLHQcREVGxohU4d9BQkpKKDz/8UHzwCREREREgMalwdHRE/fr1ERgYiMDAQDRv3hw2NjZyx0ZERFRkOPxhOElJxbFjx7B//36Eh4dj4cKFSE9P10kyOnbsKHecREREbxSTCsNJuvujYcOG+Pzzz7F161YkJSUhIiICtWvXxpw5cwx6mhkREVFxJQiCLFtpIqmnAsi7w+Npb0V4eDjUajU6duyIwMBAGcMjIiKikkJSUlG+fHlkZmYiICAAgYGBmDhxIurVqwelUlLHBxERUbHDlaMNJykLcHR0REZGBhISEpCYmIiHDx8iKytL7tiIiIiKDFfUNJykpOLixYuIj4/HuHHjkJKSgjFjxsDe3h7+/v74v//7P7ljJCIiohJA8pyKMmXKoHv37mjXrh0OHTqEtWvXYvny5Thy5AimT58uZ4xERERvnMDFrwwmKanYsWMHwsPDsX//fkRGRsLc3BxNmzbF9OnTOVGTiIjeCqVt6EIOkpKK7t27o2nTpggODsaPP/6IRo0awdhYcqcHERERvQUkZQKPHz9mEkFERG819lQYTlJmwISCiIjednygmOG4sAQRERHJgl0OREREenD4w3BMKoiIiPQQuKKmwZhUEBER6cGeCsNxTgURERHJgj0VREREenBFTcMxqSAiItJDy+EPg3H4g4iIiGTBngoiIiI9ePeH4ZhUEBER6cG7PwzH4Q8iIiKSBXsqiIiI9ODdH4ZjUkFERKQHhz8Mx6SCiIhID07UNBznVBAREZEsFIIgsH+nmMjOzkZoaChCQkKgUqmKOhwqYvw80PP4maDijklFMZKamgpbW1ukpKTAxsamqMOhIsbPAz2Pnwkq7jj8QURERLJgUkFERESyYFJBREREsmBSUYyoVCpMmTKFE7AIAD8PlB8/E1TccaImERERyYI9FURERCQLJhVEREQkCyYVb8DNmzfxzz//FHUY9IYkJydj9erVUKvVAICHDx9i9erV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",
      "text/plain": [
       "<Figure size 640x480 with 2 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "sns.heatmap(\n",
    "    df[['math score', 'reading score',\n",
    "        'writing score']].corr(),\n",
    "    annot=True,\n",
    "    cmap='coolwarm'\n",
    ")\n",
    "\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1d38dba7",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": ".venv (3.14.10)",
   "language": "python",
   "name": "python3"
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
   "version": "3.14.10"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
