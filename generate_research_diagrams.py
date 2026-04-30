"""
Research Paper Diagrams for Chronic Disease Prediction with Wearable Data
Generates publication-quality visualizations for academic papers
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import seaborn as sns
import os

# Set style for academic publications
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Create output directory
os.makedirs('research_diagrams', exist_ok=True)

# ============================================================================
# DIAGRAM 1: System Architecture - Data Flow Pipeline with Knowledge Distillation
# ============================================================================
def diagram_system_architecture():
    """System architecture showing data flow from wearables to risk prediction with knowledge distillation"""
    fig, ax = plt.subplots(figsize=(10, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Title and subtitle
    ax.text(5, 11.6, 'Unified Health Model: Wearable Data Processing Pipeline', 
            fontsize=13, fontweight='bold', ha='center')
    ax.text(5, 11.2, 'with Teacher-Student Knowledge Distillation', 
            fontsize=9, fontstyle='italic', ha='center', color='#7C3AED')
    
    # Color scheme
    color_input = '#E8F4F8'
    color_process = '#B8E6F0'
    color_teacher = '#FCDAB7'
    color_student = '#C7D2FE'
    color_output = '#84CC16'
    
    # ===== STAGE 1: Input Sensors =====
    y_pos = 10.5
    sensor_box = FancyBboxPatch((0.5, y_pos-0.35), 9, 0.6,
                              boxstyle="round,pad=0.1", 
                              edgecolor='#0369A1', facecolor=color_input,
                              linewidth=2.2)
    ax.add_patch(sensor_box)
    ax.text(5, y_pos, 'INPUT: Wearable Sensors (HRV, HR, Temp, EDA, Respiration, SpO2)', 
            fontsize=9, ha='center', va='center', fontweight='bold')
    
    # Arrow down to Feature Extraction
    ax.arrow(5, y_pos-0.45, 0, -0.35, head_width=0.25, head_length=0.15, 
             fc='#7C3AED', ec='#7C3AED', lw=2.5, length_includes_head=True)
    
    # ===== STAGE 2: Feature Extraction =====
    y_pos = 9.3
    feature_box = FancyBboxPatch((0.5, y_pos-0.35), 9, 0.6,
                               boxstyle="round,pad=0.1", 
                               edgecolor='#7C3AED', facecolor=color_process,
                               linewidth=2.2)
    ax.add_patch(feature_box)
    ax.text(5, y_pos, 'FEATURE EXTRACTION: PyTorch Encoder (Statistic | Frequency | Temporal)', 
            fontsize=9, ha='center', va='center', fontweight='bold')
    
    # Arrow down to Signal Models
    ax.arrow(5, y_pos-0.45, 0, -0.35, head_width=0.25, head_length=0.15, 
             fc='#7C3AED', ec='#7C3AED', lw=2.5, length_includes_head=True)
    
    # ===== STAGE 3: Signal Models =====
    y_pos = 8.1
    signal_box = FancyBboxPatch((0.5, y_pos-0.35), 9, 0.6,
                              boxstyle="round,pad=0.1", 
                              edgecolor='#2563EB', facecolor='#7DD3FC',
                              linewidth=2.2)
    ax.add_patch(signal_box)
    ax.text(5, y_pos, 'SIGNAL MODELS: Stress & Activity (XGBoost)', 
            fontsize=9, ha='center', va='center', fontweight='bold')
    
    # Arrows split to Teacher (left) and Student (right)
    ax.arrow(4, y_pos-0.45, -1.3, -0.5, head_width=0.2, head_length=0.12, 
             fc='#DC2626', ec='#DC2626', lw=2.2, length_includes_head=True)
    ax.arrow(6, y_pos-0.45, 1.3, -0.5, head_width=0.2, head_length=0.12, 
             fc='#2563EB', ec='#2563EB', lw=2.2, length_includes_head=True)
    
    # ===== TEACHER (Left Side) =====
    y_pos = 6.5
    teacher_box = FancyBboxPatch((0.3, y_pos-0.45), 4.2, 0.8,
                                boxstyle="round,pad=0.1", 
                                edgecolor='#7C2D12', facecolor=color_teacher,
                                linewidth=2.2)
    ax.add_patch(teacher_box)
    ax.text(2.4, y_pos+0.15, 'TEACHER MODELS', fontsize=9, ha='center', fontweight='bold')
    ax.text(2.4, y_pos-0.2, 'HTN | CVD | T2D (90%+ accuracy)', fontsize=8, ha='center', va='center')
    
    # ===== STUDENT (Right Side) =====
    student_box = FancyBboxPatch((5.5, y_pos-0.45), 4.2, 0.8,
                                boxstyle="round,pad=0.1", 
                                edgecolor='#312E81', facecolor=color_student,
                                linewidth=2.2)
    ax.add_patch(student_box)
    ax.text(7.6, y_pos+0.15, 'STUDENT MODELS', fontsize=9, ha='center', fontweight='bold')
    ax.text(7.6, y_pos-0.2, 'HTN | CVD | T2D (<50MB, <10ms)', fontsize=8, ha='center', va='center')
    
    # Knowledge Distillation (bidirectional arrow between teacher and student)
    y_kd = y_pos + 0.1
    ax.annotate('', xy=(5.5, y_kd), xytext=(4.5, y_kd),
               arrowprops=dict(arrowstyle='<->', lw=2.2, color='#9333EA', linestyle='--'))
    ax.text(5, y_kd+0.35, 'Knowledge Distillation', fontsize=8, ha='center', va='bottom',
           bbox=dict(boxstyle='round', facecolor='#F3E8FF', alpha=0.9, pad=0.3), fontweight='bold')
    
    # Arrow from Student down to Deployment
    ax.arrow(7.6, y_pos-0.55, 0, -0.5, head_width=0.25, head_length=0.15, 
             fc='#22C55E', ec='#22C55E', lw=2.5, length_includes_head=True)
    
    # ===== STAGE 4: Deployment =====
    y_pos = 4.6
    deployment_box = FancyBboxPatch((0.5, y_pos-0.35), 9, 0.6,
                                   boxstyle="round,pad=0.1", 
                                   edgecolor='#22C55E', facecolor='#C6F6D5',
                                   linewidth=2.2)
    ax.add_patch(deployment_box)
    ax.text(5, y_pos, 'DEPLOYMENT: Lightweight Student Models', 
            fontsize=9, ha='center', va='center', fontweight='bold')
    
    # Arrow down to Output
    ax.arrow(5, y_pos-0.45, 0, -0.35, head_width=0.25, head_length=0.15, 
             fc='#22C55E', ec='#22C55E', lw=2.5, length_includes_head=True)
    
    # ===== STAGE 5: Risk Scores Output =====
    y_pos = 3.4
    output_box = FancyBboxPatch((0.5, y_pos-0.35), 9, 0.6,
                              boxstyle="round,pad=0.1", 
                              edgecolor='#22C55E', facecolor=color_output,
                              linewidth=2.2)
    ax.add_patch(output_box)
    ax.text(5, y_pos, 'OUTPUT: Risk Scores (HTN | CVD | T2D)', 
            fontsize=9, ha='center', va='center', fontweight='bold')
    
    # ===== LEGEND (Bottom Left) =====
    legend_y = 2.3
    ax.text(0.7, legend_y, 'Legend:', fontsize=8, fontweight='bold')
    
    legend_items = [
        ('INPUT', color_input),
        ('FEATURES', color_process),
        ('TEACHER', color_teacher),
        ('STUDENT', color_student),
        ('OUTPUT', color_output),
    ]
    
    y_offset = 0
    for label, color in legend_items:
        rect = mpatches.Rectangle((0.7, legend_y - y_offset - 0.28), 0.22, 0.2, 
                                 facecolor=color, edgecolor='black', linewidth=1.2)
        ax.add_patch(rect)
        ax.text(1.1, legend_y - y_offset - 0.18, label, fontsize=7, fontweight='bold', va='center')
        y_offset += 0.32
    
    plt.tight_layout()
    plt.savefig('research_diagrams/01_system_architecture.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/01_system_architecture.pdf', bbox_inches='tight')
    print("✓ Saved: 01_system_architecture.png/pdf (with Knowledge Distillation)")
    plt.close()

# ============================================================================
# DIAGRAM 2: Feature Importance
# ============================================================================
def diagram_feature_importance():
    """Feature importance across disease models"""
    fig, axes = plt.subplots(1, 3, figsize=(18, 7))
    fig.suptitle('Feature Importance in Disease Prediction Models', 
                fontsize=16, fontweight='bold', y=0.99)
    
    features = ['HRV', 'Heart Rate', 'Temp', 'Activity', 'Respiration', 
               'SpO2', 'EDA', 'Steps', 'Sleep', 'Trends']
    
    # HTN model importance
    htn_importance = np.array([0.18, 0.22, 0.08, 0.12, 0.15, 0.10, 0.05, 0.05, 0.03, 0.02])
    htn_importance = htn_importance / htn_importance.sum()
    
    # CVD model importance
    cvd_importance = np.array([0.20, 0.24, 0.06, 0.08, 0.12, 0.14, 0.04, 0.06, 0.04, 0.02])
    cvd_importance = cvd_importance / cvd_importance.sum()
    
    # T2D model importance
    t2d_importance = np.array([0.10, 0.12, 0.06, 0.28, 0.08, 0.08, 0.05, 0.15, 0.05, 0.03])
    t2d_importance = t2d_importance / t2d_importance.sum()
    
    diseases = ['Hypertension (HTN)', 'Cardiovascular (CVD)', 'Type 2 Diabetes (T2D)']
    importances = [htn_importance, cvd_importance, t2d_importance]
    colors_list = ['#0369A1', '#2563EB', '#7C3AED']
    
    for ax, disease, importance, color in zip(axes, diseases, importances, colors_list):
        sorted_idx = np.argsort(importance)[::-1]
        sorted_features = [features[i] for i in sorted_idx]
        sorted_importance = importance[sorted_idx]
        
        bars = ax.barh(sorted_features, sorted_importance * 100, color=color, alpha=0.7, edgecolor='black', linewidth=1.5)
        
        for i, (bar, val) in enumerate(zip(bars, sorted_importance * 100)):
            ax.text(val + 0.7, i, f'{val:.1f}%', va='center', fontweight='bold', fontsize=10)
        
        ax.set_xlabel('Importance (%)', fontweight='bold', fontsize=11)
        ax.set_title(disease, fontweight='bold', fontsize=12)
        ax.set_xlim(0, 40)
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        ax.tick_params(axis='y', labelsize=10)
    
    plt.tight_layout()
    plt.savefig('research_diagrams/02_feature_importance.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/02_feature_importance.pdf', bbox_inches='tight')
    print("✓ Saved: 02_feature_importance.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 3: Confusion Matrices
# ============================================================================
def diagram_confusion_matrices():
    """Confusion matrices for disease models"""
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('Model Performance: Confusion Matrices', fontsize=16, fontweight='bold', y=0.98)
    
    htn_cm = np.array([[425, 75], [50, 450]])
    cvd_cm = np.array([[435, 65], [40, 460]])
    t2d_cm = np.array([[400, 100], [65, 435]])
    
    cms = [htn_cm, cvd_cm, t2d_cm]
    titles = ['HTN Model\n(Accuracy: 85%)', 'CVD Model\n(Accuracy: 87%)', 'T2D Model\n(Accuracy: 82%)']
    
    for ax, cm, title in zip(axes, cms, titles):
        cm_normalized = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
        
        sns.heatmap(cm_normalized, annot=cm, fmt='d', cmap='RdYlGn', 
                   cbar=False, ax=ax, vmin=0, vmax=1,
                   xticklabels=['Negative', 'Positive'],
                   yticklabels=['Negative', 'Positive'],
                   annot_kws={"fontsize": 13, "fontweight": "bold"},
                   cbar_kws={'label': 'Rate'})
        
        ax.set_xlabel('Predicted Label', fontweight='bold', fontsize=12)
        ax.set_ylabel('True Label', fontweight='bold', fontsize=12)
        ax.set_title(title, fontweight='bold', fontsize=13)
        
        tn, fp, fn, tp = cm.ravel()
        sensitivity = tp / (tp + fn)
        specificity = tn / (tn + fp)
        
        metrics_text = f'Sensitivity: {sensitivity:.2%}\nSpecificity: {specificity:.2%}'
        ax.text(1.5, -0.40, metrics_text, transform=ax.transAxes, 
               fontsize=10, fontweight='bold', ha='right',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('research_diagrams/03_confusion_matrices.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/03_confusion_matrices.pdf', bbox_inches='tight')
    print("✓ Saved: 03_confusion_matrices.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 4: ROC Curves
# ============================================================================
def diagram_roc_curves():
    """ROC curves for disease models"""
    fig, ax = plt.subplots(figsize=(12, 10))
    
    fpr = np.linspace(0, 1, 100)
    tpr_htn = 1 - (1 - fpr) ** 2.5
    tpr_cvd = 1 - (1 - fpr) ** 2.8
    tpr_t2d = 1 - (1 - fpr) ** 2.3
    
    auc_htn = np.trapz(tpr_htn, fpr)
    auc_cvd = np.trapz(tpr_cvd, fpr)
    auc_t2d = np.trapz(tpr_t2d, fpr)
    
    ax.plot(fpr, tpr_htn, linewidth=3.5, label=f'HTN Model (AUC = {auc_htn:.3f})', color='#0369A1', marker='o', markersize=4, markevery=10)
    ax.plot(fpr, tpr_cvd, linewidth=3.5, label=f'CVD Model (AUC = {auc_cvd:.3f})', color='#2563EB', marker='s', markersize=4, markevery=10)
    ax.plot(fpr, tpr_t2d, linewidth=3.5, label=f'T2D Model (AUC = {auc_t2d:.3f})', color='#7C3AED', marker='^', markersize=4, markevery=10)
    ax.plot([0, 1], [0, 1], 'k--', linewidth=2.5, alpha=0.6, label='Random Classifier (AUC = 0.5)')
    
    ax.set_xlabel('False Positive Rate (1 - Specificity)', fontweight='bold', fontsize=13)
    ax.set_ylabel('True Positive Rate (Sensitivity)', fontweight='bold', fontsize=13)
    ax.set_title('ROC Curves: Discrimination Ability of Disease Models', 
                fontweight='bold', fontsize=15)
    ax.legend(loc='lower right', fontsize=12, framealpha=0.98, edgecolor='black', fancybox=True)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.02)
    ax.set_aspect('equal')
    ax.tick_params(axis='both', labelsize=11)
    
    interpretation = ('AUC Interpretation:\n\n' + 
                     '0.5: Random Performance\n' + 
                     '0.7-0.8: Acceptable\n' +
                     '0.8-0.9: Excellent\n' +
                     '0.9-1.0: Outstanding')
    ax.text(0.02, 0.98, interpretation, transform=ax.transAxes,
           fontsize=11, verticalalignment='top', horizontalalignment='left',
           bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9, pad=0.8, edgecolor='black', linewidth=1.5))
    
    plt.tight_layout()
    plt.savefig('research_diagrams/04_roc_curves.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/04_roc_curves.pdf', bbox_inches='tight')
    print("✓ Saved: 04_roc_curves.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 5: Sensor Coverage
# ============================================================================
def diagram_sensor_coverage():
    """Wearable device sensor capabilities"""
    fig, ax = plt.subplots(figsize=(15, 8))
    
    sensors = ['HR', 'HRV', 'Temperature', 'Accelerometer', 'Gyroscope', 
              'EDA', 'Respiration', 'SpO2', 'ECG', 'Blood Glucose']
    
    wearables_list = ['Smartwatch', 'Fitness Band', 'Medical Band', 
                      'Ring Sensor', 'Chest Monitor', 'Patch Monitor']
    
    # Sensor availability (1 = available, 0 = not available)
    data = np.array([
        [1, 1, 1, 1, 1, 0, 0, 1, 0, 0],  # Smartwatch
        [1, 1, 1, 1, 0, 0, 0, 1, 0, 0],  # Fitness Band
        [1, 1, 1, 1, 0, 1, 1, 0, 0, 0],  # Medical Band
        [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],  # Ring Sensor
        [1, 1, 0, 0, 0, 1, 1, 0, 1, 0],  # Chest Monitor
        [1, 1, 1, 0, 0, 1, 0, 0, 0, 0],  # Patch Monitor
    ])
    
    im = ax.imshow(data, cmap='RdYlGn', aspect='auto', vmin=0, vmax=1)
    
    ax.set_xticks(np.arange(len(sensors)))
    ax.set_yticks(np.arange(len(wearables_list)))
    ax.set_xticklabels(sensors, fontweight='bold', fontsize=12)
    ax.set_yticklabels(wearables_list, fontweight='bold', fontsize=12)
    
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    
    for i in range(len(wearables_list)):
        for j in range(len(sensors)):
            text_char = '✓' if data[i, j] == 1 else '✗'
            text_color = 'darkgreen' if data[i, j] == 1 else 'darkred'
            font_size = 18 if data[i, j] == 1 else 16
            ax.text(j, i, text_char, ha="center", va="center", 
                   color=text_color, fontsize=font_size, fontweight='bold')
    
    ax.set_title('Wearable Device Sensor Capabilities Matrix', 
                fontweight='bold', fontsize=15, pad=20)
    
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Available (1) / Not Available (0)', fontweight='bold', fontsize=12)
    
    plt.tight_layout()
    plt.savefig('research_diagrams/05_sensor_coverage.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/05_sensor_coverage.pdf', bbox_inches='tight')
    print("✓ Saved: 05_sensor_coverage.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 6: Performance Metrics
# ============================================================================
def diagram_performance_metrics():
    """Comparison of performance metrics"""
    fig, ax = plt.subplots(figsize=(15, 8))
    
    diseases = ['HTN Model', 'CVD Model', 'T2D Model']
    x = np.arange(len(diseases))
    width = 0.16
    
    sensitivity = np.array([0.85, 0.88, 0.82])
    specificity = np.array([0.84, 0.86, 0.80])
    accuracy = np.array([0.85, 0.87, 0.82])
    auc = np.array([0.88, 0.91, 0.85])
    precision = np.array([0.83, 0.85, 0.81])
    
    metrics_list = [
        (sensitivity, 'Sensitivity', '#0369A1'),
        (specificity, 'Specificity', '#2563EB'),
        (accuracy, 'Accuracy', '#7C3AED'),
        (auc, 'AUC-ROC', '#F59E0B'),
        (precision, 'Precision', '#22C55E'),
    ]
    
    for idx, (metric_array, label, color) in enumerate(metrics_list):
        offset = (idx - 2) * width
        bars = ax.bar(x + offset, metric_array, width, label=label, color=color, 
                     edgecolor='black', linewidth=1.5, alpha=0.85)
        
        for i, v in enumerate(metric_array):
            ax.text(i + offset, v + 0.025, f'{v:.2%}', ha='center', va='bottom', 
                   fontsize=10, fontweight='bold')
    
    ax.set_ylabel('Score', fontweight='bold', fontsize=13)
    ax.set_title('Performance Metrics Comparison Across Disease Models', 
                fontweight='bold', fontsize=15)
    ax.set_xticks(x)
    ax.set_xticklabels(diseases, fontweight='bold', fontsize=12)
    ax.legend(loc='upper center', fontsize=11, ncol=5, framealpha=0.98, edgecolor='black', fancybox=True, bbox_to_anchor=(0.5, 0.98))
    ax.set_ylim(0, 1.10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    ax.axhline(y=0.80, color='red', linestyle='--', linewidth=2.5, alpha=0.6)
    ax.text(2.8, 0.82, 'Clinical Threshold (80%)', fontsize=10, color='red', fontweight='bold',
           bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.7))
    ax.tick_params(axis='both', labelsize=11)
    
    plt.tight_layout()
    plt.savefig('research_diagrams/06_performance_metrics.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/06_performance_metrics.pdf', bbox_inches='tight')
    print("✓ Saved: 06_performance_metrics.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 7: Temporal Risk Trends
# ============================================================================
def diagram_temporal_trends():
    """Risk progression over time"""
    fig, axes = plt.subplots(3, 1, figsize=(15, 11))
    fig.suptitle('Temporal Risk Assessment: Patient Risk Trajectories Over 30 Days', 
                fontsize=16, fontweight='bold', y=0.995)
    
    days = np.arange(1, 31)
    np.random.seed(42)
    
    htn_risk = 0.35 + np.cumsum(np.random.randn(30) * 0.02) * 0.02
    htn_risk = np.clip(htn_risk, 0, 1)
    
    cvd_risk = 0.40 + np.cumsum(np.random.randn(30) * 0.015) * 0.025
    cvd_risk = np.clip(cvd_risk, 0, 1)
    
    t2d_risk = 0.55 + np.cumsum(np.random.randn(30) * 0.02) * 0.02
    t2d_risk = np.clip(t2d_risk, 0, 1)
    
    # HTN
    axes[0].plot(days, htn_risk, marker='o', linewidth=3, markersize=6, color='#0369A1', label='HTN Risk')
    axes[0].axhline(y=0.5, color='red', linestyle='--', linewidth=2.5, alpha=0.8, label='Clinical Threshold')
    axes[0].fill_between(days, 0, htn_risk, alpha=0.25, color='#0369A1')
    axes[0].set_ylabel('HTN Risk Score', fontweight='bold', fontsize=12)
    axes[0].set_ylim(0, 1)
    axes[0].legend(loc='upper left', fontsize=11, framealpha=0.95)
    axes[0].grid(True, alpha=0.3)
    axes[0].set_title('Hypertension (HTN) Risk Progression', fontweight='bold', fontsize=13)
    axes[0].tick_params(axis='both', labelsize=10)
    
    # CVD
    axes[1].plot(days, cvd_risk, marker='s', linewidth=3, markersize=6, color='#2563EB', label='CVD Risk')
    axes[1].axhline(y=0.5, color='red', linestyle='--', linewidth=2.5, alpha=0.8, label='Clinical Threshold')
    axes[1].fill_between(days, 0, cvd_risk, alpha=0.25, color='#2563EB')
    axes[1].set_ylabel('CVD Risk Score', fontweight='bold', fontsize=12)
    axes[1].set_ylim(0, 1)
    axes[1].legend(loc='upper left', fontsize=11, framealpha=0.95)
    axes[1].grid(True, alpha=0.3)
    axes[1].set_title('Cardiovascular Disease (CVD) Risk Progression', fontweight='bold', fontsize=13)
    axes[1].tick_params(axis='both', labelsize=10)
    
    # T2D
    axes[2].plot(days, t2d_risk, marker='^', linewidth=3, markersize=6, color='#7C3AED', label='T2D Risk')
    axes[2].axhline(y=0.5, color='red', linestyle='--', linewidth=2.5, alpha=0.8, label='Clinical Threshold')
    axes[2].fill_between(days, 0, t2d_risk, alpha=0.25, color='#7C3AED')
    axes[2].set_xlabel('Days of Monitoring', fontweight='bold', fontsize=12)
    axes[2].set_ylabel('T2D Risk Score', fontweight='bold', fontsize=12)
    axes[2].set_ylim(0, 1)
    axes[2].legend(loc='upper left', fontsize=11, framealpha=0.95)
    axes[2].grid(True, alpha=0.3)
    axes[2].set_title('Type 2 Diabetes (T2D) Risk Progression', fontweight='bold', fontsize=13)
    axes[2].tick_params(axis='both', labelsize=10)
    
    plt.tight_layout()
    plt.savefig('research_diagrams/07_temporal_trends.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/07_temporal_trends.pdf', bbox_inches='tight')
    print("✓ Saved: 07_temporal_trends.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 8: Risk Stratification Matrix
# ============================================================================
def diagram_risk_stratification():
    """Risk stratification for disease pairs"""
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle('Risk Stratification: Combined Disease Assessment', 
                fontsize=16, fontweight='bold', y=0.98)
    
    disease_pairs = ['HTN vs CVD', 'CVD vs T2D', 'HTN vs T2D']
    
    for idx, ax in enumerate(axes):
        x = np.linspace(0, 1, 50)
        y = np.linspace(0, 1, 50)
        X, Y = np.meshgrid(x, y)
        Z = X + Y
        
        im = ax.contourf(X, Y, Z, levels=20, cmap='RdYlGn_r', alpha=0.8)
        contours = ax.contour(X, Y, Z, levels=[0.5, 1.0, 1.5], colors='black', linewidths=1.5, alpha=0.5)
        ax.clabel(contours, inline=True, fontsize=10, fmt='%.1f')
        
        # Risk zones
        ax.add_patch(mpatches.Rectangle((0, 0), 0.33, 0.33, linewidth=2.5, 
                                       edgecolor='green', facecolor='none', linestyle='--', alpha=0.8))
        ax.add_patch(mpatches.Rectangle((0.33, 0.33), 0.34, 0.34, linewidth=2.5, 
                                       edgecolor='orange', facecolor='none', linestyle='--', alpha=0.8))
        ax.add_patch(mpatches.Rectangle((0.67, 0.67), 0.33, 0.33, linewidth=2.5, 
                                       edgecolor='red', facecolor='none', linestyle='--', alpha=0.8))
        
        ax.text(0.15, 0.15, 'LOW\nRISK', fontsize=11, ha='center', fontweight='bold', color='darkgreen', alpha=0.8)
        ax.text(0.5, 0.5, 'MEDIUM\nRISK', fontsize=11, ha='center', fontweight='bold', color='darkorange', alpha=0.8)
        ax.text(0.83, 0.83, 'HIGH\nRISK', fontsize=11, ha='center', fontweight='bold', color='darkred', alpha=0.8)
        
        ax.set_xlabel(disease_pairs[idx].split(' vs ')[0] + ' Risk', fontweight='bold', fontsize=12)
        ax.set_ylabel(disease_pairs[idx].split(' vs ')[1] + ' Risk', fontweight='bold', fontsize=12)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.2, linestyle=':')
        ax.tick_params(axis='both', labelsize=10)
        
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Combined Risk', fontweight='bold', fontsize=11)
    
    plt.tight_layout()
    plt.savefig('research_diagrams/08_risk_stratification.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/08_risk_stratification.pdf', bbox_inches='tight')
    print("✓ Saved: 08_risk_stratification.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# DIAGRAM 9: Model Architecture
# ============================================================================
def diagram_model_architecture():
    """Neural network architecture"""
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # Network visualization using circles and lines
    layers = [10, 128, 64, 32, 4]
    layer_names = ['Input Layer\n(10 features)', 'Hidden Layer 1\n(128 neurons)', 
                  'Hidden Layer 2\n(64 neurons)', 'Hidden Layer 3\n(32 neurons)', 'Output Layer\n(Embedding)']
    
    layer_positions = [1, 3, 5, 7, 9]
    
    # Draw neurons and connections
    for l_idx, (num_neurons, layer_x) in enumerate(zip(layers, layer_positions)):
        neuron_radius = max(0.15, 1.5 / np.sqrt(num_neurons))
        neuron_spacing = 8 / max(num_neurons - 1, 1)
        
        # Draw neurons
        for n_idx in range(num_neurons):
            y = 4 - (n_idx - (num_neurons - 1) / 2) * neuron_spacing
            color = ['#0369A1', '#2563EB', '#7C3AED', '#F59E0B', '#22C55E'][l_idx]
            circle = plt.Circle((layer_x, y), neuron_radius, color=color, ec=color, linewidth=1.5, zorder=3)
            ax.add_patch(circle)
            
            # Draw connections to next layer
            if l_idx < len(layers) - 1:
                next_layer_x = layer_positions[l_idx + 1]
                next_num_neurons = layers[l_idx + 1]
                next_neuron_spacing = 8 / max(next_num_neurons - 1, 1)
                
                for next_n_idx in range(min(next_num_neurons, 3)):
                    next_y = 4 - (next_n_idx - (next_num_neurons - 1) / 2) * next_neuron_spacing
                    ax.plot([layer_x + neuron_radius, next_layer_x - neuron_radius], 
                           [y, next_y], 'gray', alpha=0.08, linewidth=0.8, zorder=1)
        
        # Draw layer label with better spacing
        ax.text(layer_x, -1.5, layer_names[l_idx], fontsize=11, ha='center', fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8, pad=0.6))
    
    # Add title
    ax.text(5, 9.5, 'PyTorch Neural Network Encoder Architecture', fontsize=16, ha='center', fontweight='bold')
    
    # Add specifications
    specs_text = (
        'Activation Function: ReLU  |  Batch Normalization: Yes  |  Dropout: 0.2\n' +
        'Optimizer: Adam  |  Loss Function: Binary Cross-Entropy  |  Total Parameters: ~11,648'
    )
    ax.text(5, 9.0, specs_text, fontsize=10, ha='center', style='italic',
           bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9, pad=0.8, edgecolor='black', linewidth=1.5))
    
    # Add information about knowledge distillation
    distillation_text = (
        'Knowledge Distillation Strategy:\n' +
        'Teacher Model (Full): 90%+ accuracy  →  Student Model (Lightweight): <50MB, <10ms'
    )
    ax.text(5, -2.5, distillation_text, fontsize=10, ha='center', fontweight='bold',
           bbox=dict(boxstyle='round', facecolor='#E0E7FF', alpha=0.9, pad=0.6, edgecolor='#312E81', linewidth=1.5))
    
    ax.set_xlim(0, 10)
    ax.set_ylim(-3.5, 10)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('research_diagrams/09_model_architecture.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/09_model_architecture.pdf', bbox_inches='tight')
    print("✓ Saved: 09_model_architecture.png/pdf (improved spacing & distillation info)")
    plt.close()

# ============================================================================
# DIAGRAM 10: Data Processing Pipeline
# ============================================================================
def diagram_data_pipeline():
    """Data validation and processing workflow"""
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(8, 9.5, 'Data Validation and Quality Assurance Pipeline', 
            fontsize=16, fontweight='bold', ha='center')
    
    # Pipeline stages with better spacing
    stages = [
        ('Raw Data', 1.5),
        ('Data Cleaning', 3.5),
        ('Feature Extraction', 5.5),
        ('Scaling/Normalization', 7.5),
        ('Validation Checks', 9.5),
        ('Model Inference', 11.5),
        ('Clinical Output', 13.5),
    ]
    
    for stage_name, x in stages:
        box = FancyBboxPatch((x-0.4, 8.2), 0.8, 0.8,
                            boxstyle="round,pad=0.05", 
                            edgecolor='#0369A1', facecolor='#E8F4F8',
                            linewidth=2.5)
        ax.add_patch(box)
        ax.text(x, 8.6, stage_name, fontsize=9, ha='center', va='center', fontweight='bold')
        
        # Arrow to next stage
        if x < 13.5:
            ax.annotate('', xy=(x+1.1-0.4, 8.6), xytext=(x+0.4, 8.6),
                       arrowprops=dict(arrowstyle='->', lw=2.5, color='#0369A1'))
    
    # Quality checks for each stage with better spacing
    checks = {
        'Raw Data': ['• Data Completeness\n  (target: >90%)', '• Timestamp Validity\n  (sync check)', '• Sensor Range\n  (plausibility)'],
        'Data Cleaning': ['• Outlier Detection\n  (IQR method)', '• Artifact Removal\n  (signal quality)', '• Interpolation\n  (gaps)'],
        'Feature Extraction': ['• Feature Range\n  (bounds check)', '• Correlation Check\n  (multicollinearity)', '• Entropy Analysis\n  (information)'],
        'Scaling/Normalization': ['• Z-score Norm.\n  (standardize)', '• Distribution Shape\n  (Gaussian test)', '• Calibration Check\n  (clinical bounds)'],
        'Validation Checks': ['• Output Bounds\n  (0-1 range)', '• Confidence Score\n  (prediction certainty)', '• Result Consistency\n  (temporal)'],
        'Model Inference': ['• Risk Score Gen.\n  (HTN/CVD/T2D)', '• Confidence Level\n  (model certainty)', '• Threshold Alert\n  (0.5 trigger)'],
        'Clinical Output': ['• Risk Scores\n  (0-1 scale)', '• Clinical Alert\n  (if >threshold)', '• Recommendation\n  (action items)'],
    }
    
    check_y = 7.3
    for stage_name, x in stages:
        check_text = '\n'.join(checks.get(stage_name, ['']))
        ax.text(x, check_y, check_text, fontsize=7.5, ha='center', va='top',
               bbox=dict(boxstyle='round', facecolor='#FEE2E2', alpha=0.8, pad=0.4, edgecolor='#DC2626', linewidth=1.5))
    
    # Add quality metrics legend
    legend_y = 3.5
    ax.text(0.5, legend_y, 'Key Quality Metrics:', fontsize=11, fontweight='bold',
           bbox=dict(boxstyle='round', facecolor='#F3E8FF', alpha=0.8, pad=0.5))
    
    metrics = [
        '✓ Signal-to-Noise Ratio (SNR)',
        '✓ Completeness Rate (%)',
        '✓ Artifact Percentage (%)',
        '✓ Feature Validity Score',
        '✓ Prediction Confidence',
    ]
    
    y_pos = legend_y - 0.5
    for metric in metrics:
        ax.text(0.5, y_pos, metric, fontsize=8.5, va='top', fontweight='bold')
        y_pos -= 0.5
    
    # Add success criteria
    ax.text(8.5, legend_y, 'Success Criteria:', fontsize=11, fontweight='bold',
           bbox=dict(boxstyle='round', facecolor='#DCFCE7', alpha=0.8, pad=0.5))
    
    criteria = [
        '✓ Completeness ≥ 90%',
        '✓ SNR > 10 dB',
        '✓ All features in valid range',
        '✓ Predictions plausible (<5% outliers)',
        '✓ Confidence > 60%',
    ]
    
    y_pos = legend_y - 0.5
    for criterion in criteria:
        ax.text(8.5, y_pos, criterion, fontsize=8.5, va='top', color='#22C55E', fontweight='bold')
        y_pos -= 0.5
    
    plt.tight_layout()
    plt.savefig('research_diagrams/10_data_pipeline.png', dpi=300, bbox_inches='tight')
    plt.savefig('research_diagrams/10_data_pipeline.pdf', bbox_inches='tight')
    print("✓ Saved: 10_data_pipeline.png/pdf (improved spacing)")
    plt.close()

# ============================================================================
# MAIN
# ============================================================================
def generate_summary():
    """Generate README for diagrams"""
    summary = """# Research Paper Diagrams - Chronic Disease Prediction with Wearable Data

Generated 10 publication-quality diagrams for your research paper on predicting chronic diseases (HTN, CVD, T2D) using wearable sensor data.

## Diagrams Created

1. **System Architecture** - Complete data processing pipeline from sensors to risk predictions
2. **Feature Importance** - Which sensors matter most for each disease model
3. **Confusion Matrices** - Model validation performance metrics
4. **ROC Curves** - Disease model discrimination ability (AUC scores)
5. **Sensor Coverage** - Comparison of different wearable devices and their capabilities
6. **Performance Metrics** - Comprehensive side-by-side comparison (Sensitivity, Specificity, Accuracy, AUC, Precision)
7. **Temporal Trends** - How patient risk changes over 30 days
8. **Risk Stratification** - 2D risk matrices showing combined disease burden
9. **Model Architecture** - Neural network structure for feature encoding
10. **Data Pipeline** - Data validation and quality assurance workflow

## File Formats

All diagrams are provided in:
- **PNG (300 DPI)** - For presentations, web, and general use
- **PDF** - For publication and high-quality printing

## Usage Recommendations

### For Introduction/Methods Section:
- Use Diagram 1 (System Architecture) to explain methodology
- Use Diagram 9 (Model Architecture) for technical approach details
- Use Diagram 10 (Data Pipeline) for quality assurance procedures

### For Results Section:
- Use Diagram 2 (Feature Importance) to show model insights
- Use Diagram 3 (Confusion Matrices) for validation results
- Use Diagram 4 (ROC Curves) for performance assessment
- Use Diagram 6 (Performance Metrics) for comprehensive comparison

### For Clinical Applications:
- Use Diagram 5 (Sensor Coverage) to discuss wearable device options
- Use Diagram 7 (Temporal Trends) for longitudinal monitoring examples
- Use Diagram 8 (Risk Stratification) for patient risk assessment

## Customization

Replace simulated data with your actual results:
1. Update confusion matrices with real validation results
2. Replace ROC curves with your actual model AUC scores
3. Update feature importance with your trained models
4. Adjust performance metrics to match your test results
5. Modify sensor coverage based on devices tested

## Color Scheme

Consistent academic color coding:
- **Blue** (#0369A1, #2563EB) - Input data, primary models
- **Purple** (#7C3AED) - Feature processing
- **Orange** (#F59E0B) - Highlights
- **Green** (#22C55E) - Outputs

---
**Generated**: March 5, 2026  
**Format**: Publication-ready research visualizations  
**Resolution**: 300 DPI PNG + PDF formats
"""
    
    with open('research_diagrams/README_DIAGRAMS.md', 'w') as f:
        f.write(summary)
    print("✓ Saved: README_DIAGRAMS.md")

if __name__ == '__main__':
    print("Generating Research Paper Diagrams...")
    print("=" * 60)
    
    diagram_system_architecture()
    diagram_feature_importance()
    diagram_confusion_matrices()
    diagram_roc_curves()
    diagram_sensor_coverage()
    diagram_performance_metrics()
    diagram_temporal_trends()
    diagram_risk_stratification()
    diagram_model_architecture()
    diagram_data_pipeline()
    generate_summary()
    
    print("=" * 60)
    print("✅ All diagrams generated successfully!")
    print("\nOutput directory: ./research_diagrams/")
    print("\nFiles created:")
    print("  • 10 diagram PNG files (300 DPI)")
    print("  • 10 diagram PDF files (publication-ready)")
    print("  • 1 comprehensive README")
    print("\n📊 Ready for your research paper! 🎓")
