import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter, FFMpegWriter
import matplotlib.patches as patches
import matplotlib.colors as mcolors
from matplotlib import gridspec

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

class BinPackingSolver:
    """装箱算法求解器基类"""
    
    def __init__(self, bin_capacity=1.0):
        self.bin_capacity = bin_capacity
        self.bins = []
        self.history = []  # 记录每一步的状态，用于动画
    
    def solve(self, items):
        """解决装箱问题，子类需要实现具体算法"""
        raise NotImplementedError("子类必须实现solve方法")
    
    def reset(self):
        """重置求解器状态"""
        self.bins = []
        self.history = []

class NextFitSolver(BinPackingSolver):
    """Next Fit 算法"""
    
    def solve(self, items):
        self.reset()
        current_bin = []
        current_remaining = self.bin_capacity
        
        # 记录初始状态
        self.history.append({
            'bins': [current_bin.copy()] if current_bin else [],
            'current_item': None,
            'current_bin': 0,
            'action': '开始'
        })
        
        for i, item in enumerate(items):
            # 记录当前尝试的物品
            self.history.append({
                'bins': [b.copy() for b in self.bins] + [current_bin.copy()] if current_bin else [b.copy() for b in self.bins],
                'current_item': item,
                'current_bin': len(self.bins),
                'action': f'处理物品 {i+1} (大小: {item:.2f})'
            })
            
            if item > current_remaining:
                # 关闭当前箱子，开启新箱子
                if current_bin:
                    self.bins.append(current_bin)
                current_bin = [item]
                current_remaining = self.bin_capacity - item
                
                self.history.append({
                    'bins': [b.copy() for b in self.bins] + [current_bin.copy()],
                    'current_item': item,
                    'current_bin': len(self.bins),
                    'action': f'物品 {i+1} 放不下，开启新箱子'
                })
            else:
                # 放入当前箱子
                current_bin.append(item)
                current_remaining -= item
                
                self.history.append({
                    'bins': [b.copy() for b in self.bins] + [current_bin.copy()],
                    'current_item': item,
                    'current_bin': len(self.bins),
                    'action': f'物品 {i+1} 放入当前箱子'
                })
        
        # 处理最后一个箱子
        if current_bin:
            self.bins.append(current_bin)
            
        self.history.append({
            'bins': [b.copy() for b in self.bins],
            'current_item': None,
            'current_bin': None,
            'action': '完成装箱'
        })
        
        return self.bins

class FirstFitSolver(BinPackingSolver):
    """First Fit 算法"""
    
    def solve(self, items):
        self.reset()
        self.bins = []  # 所有打开的箱子
        
        self.history.append({
            'bins': [],
            'current_item': None,
            'current_bin': None,
            'action': '开始'
        })
        
        for i, item in enumerate(items):
            placed = False
            
            # 记录当前尝试的物品
            self.history.append({
                'bins': [b.copy() for b in self.bins],
                'current_item': item,
                'current_bin': None,
                'action': f'处理物品 {i+1} (大小: {item:.2f})'
            })
            
            # 尝试放入已有箱子
            for bin_idx, bin_items in enumerate(self.bins):
                bin_used = sum(bin_items)
                if bin_used + item <= self.bin_capacity:
                    # 可以放入这个箱子
                    self.bins[bin_idx].append(item)
                    placed = True
                    
                    self.history.append({
                        'bins': [b.copy() for b in self.bins],
                        'current_item': item,
                        'current_bin': bin_idx,
                        'action': f'物品 {i+1} 放入箱子 {bin_idx+1}'
                    })
                    break
            
            # 如果没放下，开新箱子
            if not placed:
                self.bins.append([item])
                
                self.history.append({
                    'bins': [b.copy() for b in self.bins],
                    'current_item': item,
                    'current_bin': len(self.bins) - 1,
                    'action': f'物品 {i+1} 放不下，开启新箱子'
                })
        
        self.history.append({
            'bins': [b.copy() for b in self.bins],
            'current_item': None,
            'current_bin': None,
            'action': '完成装箱'
        })
        
        return self.bins

class BestFitSolver(BinPackingSolver):
    """Best Fit 算法"""
    
    def solve(self, items):
        self.reset()
        self.bins = []
        
        self.history.append({
            'bins': [],
            'current_item': None,
            'current_bin': None,
            'action': '开始'
        })
        
        for i, item in enumerate(items):
            best_bin = None
            best_remaining = self.bin_capacity + 1  # 初始化为大于容量
            
            # 记录当前尝试的物品
            self.history.append({
                'bins': [b.copy() for b in self.bins],
                'current_item': item,
                'current_bin': None,
                'action': f'处理物品 {i+1} (大小: {item:.2f})'
            })
            
            # 寻找最佳箱子
            for bin_idx, bin_items in enumerate(self.bins):
                bin_used = sum(bin_items)
                remaining = self.bin_capacity - bin_used - item
                if remaining >= 0 and remaining < best_remaining:
                    best_remaining = remaining
                    best_bin = bin_idx
            
            if best_bin is not None:
                # 放入最佳箱子
                self.bins[best_bin].append(item)
                
                self.history.append({
                    'bins': [b.copy() for b in self.bins],
                    'current_item': item,
                    'current_bin': best_bin,
                    'action': f'物品 {i+1} 放入箱子 {best_bin+1} (剩余空间最小)'
                })
            else:
                # 开新箱子
                self.bins.append([item])
                
                self.history.append({
                    'bins': [b.copy() for b in self.bins],
                    'current_item': item,
                    'current_bin': len(self.bins) - 1,
                    'action': f'物品 {i+1} 放不下，开启新箱子'
                })
        
        self.history.append({
            'bins': [b.copy() for b in self.bins],
            'current_item': None,
            'current_bin': None,
            'action': '完成装箱'
        })
        
        return self.bins

class FirstFitDecreasingSolver(BinPackingSolver):
    """First Fit Decreasing 算法"""
    
    def solve(self, items):
        self.reset()
        # 先对物品降序排序
        sorted_items = sorted(items, reverse=True)
        
        self.history.append({
            'bins': [],
            'current_item': None,
            'current_bin': None,
            'action': f'开始，物品已按大小降序排序: {sorted_items}'
        })
        
        # 使用First Fit算法
        ff_solver = FirstFitSolver(self.bin_capacity)
        result = ff_solver.solve(sorted_items)
        
        # 合并历史记录
        self.bins = result
        self.history = ff_solver.history
        self.history[0]['action'] = f'开始，物品已按大小降序排序: {sorted_items}'
        
        return self.bins

class BestFitDecreasingSolver(BinPackingSolver):
    """Best Fit Decreasing 算法"""
    
    def solve(self, items):
        self.reset()
        # 先对物品降序排序
        sorted_items = sorted(items, reverse=True)
        
        self.history.append({
            'bins': [],
            'current_item': None,
            'current_bin': None,
            'action': f'开始，物品已按大小降序排序: {sorted_items}'
        })
        
        # 使用Best Fit算法
        bf_solver = BestFitSolver(self.bin_capacity)
        result = bf_solver.solve(sorted_items)
        
        # 合并历史记录
        self.bins = result
        self.history = bf_solver.history
        self.history[0]['action'] = f'开始，物品已按大小降序排序: {sorted_items}'
        
        return self.bins

class BinPackingAnimation:
    """装箱算法动画演示系统"""
    
    def __init__(self, items, bin_capacity=1.0, algorithm='NextFit'):
        """
        初始化动画系统
        
        :param items: 物品大小列表
        :param bin_capacity: 箱子容量
        :param algorithm: 算法名称 ('NextFit', 'FirstFit', 'BestFit', 'FirstFitDecreasing', 'BestFitDecreasing')
        """
        self.items = items
        self.bin_capacity = bin_capacity
        self.algorithm = algorithm
        
        # 根据算法选择求解器
        self.solver = self.create_solver(algorithm)
        
        # 求解并获取历史记录
        self.solver.solve(items)
        self.history = self.solver.history
        self.current_frame = 0
        
        # 设置图形 - 使用更精细的网格划分
        self.fig = plt.figure(figsize=(16, 12))
        
        # 创建3x2的网格布局
        gs = gridspec.GridSpec(3, 2, height_ratios=[3, 1, 1], width_ratios=[3, 1])
        
        # 主图区域（箱子展示）
        self.ax_main = plt.subplot(gs[0, :])
        
        # 信息区域细分
        self.ax_step_info = plt.subplot(gs[1, 0])  # 步骤信息
        self.ax_items_info = plt.subplot(gs[1, 1])  # 物品信息
        self.ax_algorithm_info = plt.subplot(gs[2, 0])  # 算法信息
        self.ax_stats_info = plt.subplot(gs[2, 1])  # 统计信息
        
        # 颜色映射
        self.colors = list(mcolors.TABLEAU_COLORS.values())
        
        # 初始化图形
        self.init_plot()
    
    def create_solver(self, algorithm):
        """根据算法名称创建对应的求解器"""
        solvers = {
            'NextFit': NextFitSolver,
            'FirstFit': FirstFitSolver,
            'BestFit': BestFitSolver,
            'FirstFitDecreasing': FirstFitDecreasingSolver,
            'BestFitDecreasing': BestFitDecreasingSolver
        }
        
        if algorithm not in solvers:
            raise ValueError(f"不支持的算法: {algorithm}")
        
        return solvers[algorithm](self.bin_capacity)
    
    def init_plot(self):
        """初始化图形"""
        # 主图设置
        self.ax_main.set_xlim(-0.5, 10.5)
        self.ax_main.set_ylim(-0.5, self.bin_capacity + 0.5)
        self.ax_main.set_aspect('equal')
        self.ax_main.set_title(f'{self.algorithm} 算法装箱过程演示', fontsize=16, fontweight='bold')
        self.ax_main.set_xlabel('箱子序列')
        self.ax_main.set_ylabel('箱子容量')
        
        # 步骤信息区域
        self.ax_step_info.set_xlim(0, 1)
        self.ax_step_info.set_ylim(0, 1)
        self.ax_step_info.axis('off')
        self.step_title = self.ax_step_info.text(0.02, 0.95, '步骤信息', fontsize=12, 
                                                fontweight='bold', va='top', ha='left')
        self.step_text = self.ax_step_info.text(0.02, 0.75, '', fontsize=10, 
                                               va='top', ha='left', wrap=True)
        
        # 物品信息区域
        self.ax_items_info.set_xlim(0, 1)
        self.ax_items_info.set_ylim(0, 1)
        self.ax_items_info.axis('off')
        self.items_title = self.ax_items_info.text(0.02, 0.95, '物品列表', fontsize=12, 
                                                  fontweight='bold', va='top', ha='left')
        
        # 显示物品列表（限制显示行数，避免溢出）
        items_str = ""
        for i, size in enumerate(self.items):
            if i < 10:  # 最多显示10个物品
                items_str += f"物品 {i+1}: 大小 {size:.2f}\n"
            elif i == 10:
                items_str += f"... (共{len(self.items)}个物品)\n"
                break
        self.items_text = self.ax_items_info.text(0.02, 0.75, items_str, fontsize=9, 
                                                 va='top', ha='left')
        
        # # 箱子容量信息
        # self.capacity_text = self.ax_items_info.text(0.02, 0.25, 
        #                                             f'箱子容量: {self.bin_capacity}', 
        #                                             fontsize=10, va='top', ha='left')
        
        # 算法信息区域
        self.ax_algorithm_info.set_xlim(0, 1)
        self.ax_algorithm_info.set_ylim(0, 1)
        self.ax_algorithm_info.axis('off')
        self.algorithm_title = self.ax_algorithm_info.text(0.02, 0.95, '算法说明', 
                                                          fontsize=12, fontweight='bold', 
                                                          va='top', ha='left')
        
        # 显示算法说明
        algorithm_descriptions = {
            'NextFit': 'Next Fit (下次适应算法):\n• 只查看当前打开的箱子\n• 如果当前箱子能放下新物品就放进去\n• 否则关闭当前箱子，打开新箱子\n• 实现简单，但性能较差',
            'FirstFit': 'First Fit (首次适应算法):\n• 查看所有已打开的箱子\n• 将新物品放入第一个能装下它的箱子\n• 比NF智能，性能更好',
            'BestFit': 'Best Fit (最佳适应算法):\n• 查看所有已打开的箱子\n• 将新物品放入能装下它且剩余空间最小的箱子\n• 通常能产生更紧凑的装箱方案',
            'FirstFitDecreasing': 'First Fit Decreasing (首次适应递减算法):\n• 先将物品按大小降序排序\n• 然后应用First Fit算法\n• 经典的近似算法，性能接近最优解',
            'BestFitDecreasing': 'Best Fit Decreasing (最佳适应递减算法):\n• 先将物品按大小降序排序\n• 然后应用Best Fit算法\n• 与FFD类似，效果也很好'
        }
        self.algorithm_text = self.ax_algorithm_info.text(0.02, 0.75, 
                                                         algorithm_descriptions[self.algorithm], 
                                                         fontsize=9, va='top', ha='left')
        
        # 统计信息区域
        self.ax_stats_info.set_xlim(0, 1)
        self.ax_stats_info.set_ylim(0, 1)
        self.ax_stats_info.axis('off')
        self.stats_title = self.ax_stats_info.text(0.02, 0.95, '统计信息', 
                                                  fontsize=12, fontweight='bold', 
                                                  va='top', ha='left')
        self.stats_text = self.ax_stats_info.text(0.02, 0.75, '', fontsize=10, 
                                                 va='top', ha='left')
    
    def draw_bins(self, state):
        """绘制箱子状态"""
        # 清除之前的图形
        for patch in self.ax_main.patches:
            patch.remove()
        for text in self.ax_main.texts:
            if text not in [self.ax_main.title, self.ax_main.xaxis.label, self.ax_main.yaxis.label]:
                text.remove()
        
        bins = state['bins']
        current_bin = state['current_bin']
        current_item = state['current_item']
        
        # 绘制所有箱子
        for bin_idx, bin_items in enumerate(bins):
            # 箱子轮廓
            bin_color = 'red' if bin_idx == current_bin else 'black'
            bin_alpha = 1.0 if bin_idx == current_bin else 0.7
            bin_rect = patches.Rectangle((bin_idx, 0), 0.8, self.bin_capacity, 
                                       fill=False, edgecolor=bin_color, linewidth=2, alpha=bin_alpha)
            self.ax_main.add_patch(bin_rect)
            
            # 箱子编号
            self.ax_main.text(bin_idx + 0.4, -0.2, f'箱子 {bin_idx+1}', 
                            ha='center', va='top', fontsize=10)
            
            # 箱子中的物品
            current_height = 0
            for item_idx, item in enumerate(bin_items):
                color = self.colors[item_idx % len(self.colors)]
                item_rect = patches.Rectangle((bin_idx + 0.1, current_height), 
                                            0.6, item, 
                                            facecolor=color, edgecolor='black', alpha=0.8)
                self.ax_main.add_patch(item_rect)
                
                # 物品标签
                self.ax_main.text(bin_idx + 0.4, current_height + item/2, 
                                f'{item:.2f}', ha='center', va='center', fontsize=8, fontweight='bold')
                
                current_height += item
        
        # 如果有当前正在处理的物品，显示在旁边
        if current_item is not None:
            item_rect = patches.Rectangle((len(bins) + 0.5, 0), 0.6, current_item, 
                                        facecolor='yellow', edgecolor='black', alpha=0.8)
            self.ax_main.add_patch(item_rect)
            self.ax_main.text(len(bins) + 0.8, current_item/2, 
                            f'当前物品\n{current_item:.2f}', ha='left', va='center', fontsize=10)
    
    def animate(self, frame):
        """动画更新函数"""
        if frame >= len(self.history):
            return []
        
        state = self.history[frame]
        self.current_frame = frame
        
        # 更新箱子显示
        self.draw_bins(state)
        
        # 更新步骤信息
        total_items = len(self.items)
        placed_items = sum(len(bin) for bin in state['bins'])
        used_bins = len(state['bins'])
        
        step_info = f"步骤 {frame+1}/{len(self.history)}\n"
        step_info += f"操作: {state['action']}\n"
        step_info += f"已放置物品: {placed_items}/{total_items}\n"
        step_info += f"使用箱子: {used_bins}"
        
        self.step_text.set_text(step_info)
        
        # 更新统计信息
        if used_bins > 0:
            total_used = sum(sum(bin) for bin in state['bins'])
            utilization = total_used / (used_bins * self.bin_capacity) * 100
            avg_utilization = total_used / used_bins * 100
            
            stats_info = f"总空间利用率: {utilization:.1f}%\n"
            stats_info += f"平均箱子利用率: {avg_utilization:.1f}%\n"
            stats_info += f"总使用空间: {total_used:.2f}/{used_bins * self.bin_capacity:.2f}\n"
            stats_info += f"空闲空间: {used_bins * self.bin_capacity - total_used:.2f}"
        else:
            stats_info = "尚未放置任何物品"
        
        self.stats_text.set_text(stats_info)
        
        return []
    
    def run_animation(self, save_path=None, save_format='gif', fps=2):
        """运行动画
        
        :param save_path: 保存路径，如果为None则不保存
        :param save_format: 保存格式 ('gif', 'mp4')
        :param fps: 帧率
        """
        # 创建动画
        anim = FuncAnimation(self.fig, self.animate, frames=len(self.history), 
                           interval=1000//fps, blit=False, repeat=False)
        
        # 调整布局
        plt.tight_layout()
        
        # 保存动画
        if save_path:
            try:
                if save_format == 'gif':
                    writer = PillowWriter(fps=fps)
                    anim.save(save_path, writer=writer, dpi=100)
                    print(f"动画已保存为GIF: {save_path}")
                elif save_format == 'mp4':
                    writer = FFMpegWriter(fps=fps)
                    anim.save(save_path, writer=writer, dpi=100)
                    print(f"动画已保存为MP4: {save_path}")
                else:
                    print(f"不支持的格式: {save_format}")
            except Exception as e:
                print(f"保存动画时出错: {e}")
                print("请确保已安装必要的依赖:")
                print("GIF: pip install pillow")
                print("MP4: pip install ffmpeg-python")
        
        plt.show()

def main():
    """主函数：演示五种算法的动画"""
    # 固定的物品数据（不要随机）
    items = [0.5, 0.7, 0.3, 0.8, 0.2, 0.4, 0.6, 0.9, 0.1, 0.5]
    bin_capacity = 1.0
    
    print("物品数据:")
    for i, size in enumerate(items):
        print(f"物品 {i+1}: 大小 {size:.2f}")
    print(f"箱子容量: {bin_capacity}")
    print()
    
    # 五种算法
    algorithms = ['NextFit', 'FirstFit', 'BestFit', 'FirstFitDecreasing', 'BestFitDecreasing']
    
    # 让用户选择算法
    print("请选择算法:")
    for i, algo in enumerate(algorithms):
        print(f"{i+1}. {algo}")
    
    try:
        choice = int(input("请输入算法编号 (1-5): ")) - 1
        if choice < 0 or choice >= len(algorithms):
            print("无效选择，使用默认算法: NextFit")
            choice = 0
    except:
        print("无效输入，使用默认算法: NextFit")
        choice = 0
    
    selected_algorithm = algorithms[choice]
    
    # 是否保存动画
    save_animation = input("是否保存动画? (y/n): ").lower() == 'y'
    save_path = None
    save_format = 'gif'
    
    if save_animation:
        save_path = f"bin_packing_{selected_algorithm}.gif"
        format_choice = input("保存格式 (1: GIF, 2: MP4): ")
        if format_choice == '2':
            save_format = 'mp4'
            save_path = f"bin_packing_{selected_algorithm}.mp4"
    
    # 创建并运行动画
    animation = BinPackingAnimation(items, bin_capacity, selected_algorithm)
    animation.run_animation(save_path=save_path, save_format=save_format, fps=1)

if __name__ == "__main__":
    main()