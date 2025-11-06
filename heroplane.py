# 导入相应的模块
import pygame
from pygame.locals import *
import time, random


class HeroPlane:
    '''玩家飞机（英雄）'''

    def __init__(self, screen_temp):
        self.x = 200
        self.y = 400
        self.screen = screen_temp
        self.image = pygame.image.load("./images/me.png")
        self.bullet_list = []  # 用于存放玩家的子弹列表
        self.hit_count = 0  # 记录被击中次数
        self.collision_effects = []  # 碰撞效果列表

    def display(self):
        '''绘制玩家飞机'''
        # 绘制子弹
        for b in self.bullet_list:
            b.display()
            if b.heromove():
                self.bullet_list.remove(b)
        # 绘制碰撞效果
        self.update_collision_effects()
        self.screen.blit(self.image, (self.x, self.y))

    def move_left(self):
        '''左移动飞机'''
        self.x -= 10
        if self.x <= 0:
            self.x = 0

    def move_right(self):
        '''右移动飞机'''
        self.x += 10
        if self.x >= 406:
            self.x = 406

    def fire(self):
        self.bullet_list.append(Bullet(self.screen, self.x, self.y))
        # print(len(self.bullet_list))

    def bomb(self):
        bomb = pygame.image.load("./images/bomb0.png")
        self.screen.blit(bomb, (self.x, self.y))

    def add_collision_effect(self, x, y):
        """添加碰撞效果"""
        self.collision_effects.append([x, y, 10])  # x, y, 大小

    def update_collision_effects(self):
        """更新并绘制碰撞效果"""
        for effect in self.collision_effects[:]:
            x, y, size = effect
            pygame.draw.circle(self.screen, (255, 0, 0), (int(x), int(y)), size)
            effect[2] -= 1  # 减小大小
            if effect[2] <= 0:
                self.collision_effects.remove(effect)


class Bullet:
    '''子弹类'''

    def __init__(self, screen_temp, x, y):
        self.x = x + 53
        self.y = y
        self.screen = screen_temp
        self.image = pygame.image.load("./images/pd.png")

    def display(self):
        '''绘制子弹'''
        self.screen.blit(self.image, (self.x, self.y))

    def heromove(self):
        """英雄飞机的子弹移动"""
        self.y -= 10
        if self.y <= -20:
            return True

    def enemymove(self):
        """敌机子弹的移动"""
        self.y += 8
        if self.y >= 568:
            return True


class EnemyPlane:
    '''敌机类'''

    def __init__(self, screen_temp):
        self.x = random.choice(range(408))
        self.y = -75
        self.screen = screen_temp
        self.image = pygame.image.load("./images/e" + str(random.choice(range(3))) + ".png")
        self.bullet_list = []
        self.bomb_list = []

    def display(self):
        '''绘制敌机'''
        self.__fire()
        for b in self.bullet_list:
            b.display()
            if b.enemymove():
                self.bullet_list.remove(b)
        self.screen.blit(self.image, (self.x, self.y))

    def move(self, hero):
        self.y += 4
        # 敌机出屏幕

        if self.y > 568:
            return True

        # 遍历所有子弹,并执行碰撞检测
        for bo in hero.bullet_list:
            if self.x + 82 > bo.x > self.x + 22 and self.y + 60 > bo.y > self.y + 40:
                hero.bullet_list.remove(bo)
                self.__bomb()
                return True

    def __fire(self):
        if len(self.bullet_list) < 2:
            self.bullet_list.append(Bullet(self.screen, self.x, self.y))

    def __bomb(self):
        """
        如何实现加载多张图片时的动画效果？？
        :return: None
        """
        bomb = pygame.image.load("./images/bomb1.png")
        self.screen.blit(bomb, (self.x, self.y))


def key_control(hero_temp):
    '''键盘控制函数'''
    # 执行退出操作
    for event in pygame.event.get():
        if event.type == QUIT:
            print("exit()")
            exit()

    # 获取按键信息
    pressed_keys = pygame.key.get_pressed()
    # print(pressed_keys)
    # 做判断，并执行对象的操作
    if pressed_keys[K_LEFT] or pressed_keys[K_a]:
        # print("Left...")
        hero_temp.move_left()

    elif pressed_keys[K_RIGHT] or pressed_keys[K_d]:
        # print("Right...")
        hero_temp.move_right()

    if pressed_keys[K_SPACE]:
        # print("space...")
        hero_temp.fire()


def main():
    '''主程序函数 '''
    # 创建游戏窗口，
    screen = pygame.display.set_mode((512, 568), 0, 0)

    # 创建一个游戏背景
    background = pygame.image.load("./images/bg2.jpg")

    # 创建玩家飞机（英雄）
    hero = HeroPlane(screen)

    m = -968
    enemylist = []  # 存放敌机的列表
    while True:
        # 检查是否被击中20次，如果是则切换到星星效果
        if hero.hit_count >= 20:
            # 集成星星效果到当前窗口
            import stars
            # 设置星星效果的窗口大小与当前窗口一致
            stars.WINSIZE = [512, 568]
            stars.WINCENTER = [256, 284]
            # 初始化星星
            random.seed()
            starfield = stars.initialize_stars()
            clock = pygame.time.Clock()
            white = 255, 240, 200
            black = 20, 20, 40
            
            # 星星效果主循环
            done = 0
            while not done:
                screen.fill(black)
                stars.draw_stars(screen, starfield, black)
                stars.move_stars(starfield)
                stars.draw_stars(screen, starfield, white)
                pygame.display.update()
                for e in pygame.event.get():
                    if e.type == QUIT or (e.type == KEYUP and e.key == K_ESCAPE):
                        done = 1
                        break
                    elif e.type == MOUSEBUTTONDOWN and e.button == 1:
                        stars.WINCENTER[:] = list(e.pos)
                clock.tick(50)
            break
        else:
            # 绘制背景
            screen.blit(background, (0, m))
            m += 1
            if m >= 0:
                m = -968
            
            # 绘制玩家飞机
            hero.display()
            
            # 生成敌机
            if random.randint(1, 50) == 1:
                enemylist.append(EnemyPlane(screen))
            
            # 遍历敌机列表
            for enemy in enemylist[:]:
                enemy.display()
                if enemy.move(hero):
                    enemylist.remove(enemy)
            
            # 检测敌机子弹与玩家飞机的碰撞
            for enemy in enemylist:
                for bullet in enemy.bullet_list[:]:
                    if hero.x + 106 > bullet.x > hero.x and hero.y + 120 > bullet.y > hero.y:
                        # 碰撞发生
                        hero.hit_count += 1
                        # 添加碰撞效果
                        hero.add_collision_effect(bullet.x, bullet.y)
                        # 移除敌机子弹
                        enemy.bullet_list.remove(bullet)
            
            # 键盘控制
            key_control(hero)
            
            # 更新屏幕
            pygame.display.update()
            
            # 控制帧率
            time.sleep(0.01)


# 判断当前是否是主运行程序，并调用
if __name__ == "__main__":
    main()
