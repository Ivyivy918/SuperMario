#include <SFML/Graphics.hpp>
#include <SFML/Window.hpp>

int main()
{
    // SFML 2 語法：直接傳入寬、高，不使用大括號
    sf::RenderWindow window(sf::VideoMode(800, 600), "Super Mario - SFML 2");
    
    // 設定限制幀數，防止 CPU 佔用率過高
    window.setFramerateLimit(60);

    sf::CircleShape shape(100.f);
    shape.setFillColor(sf::Color::Green);

    while (window.isOpen())
    {
        // SFML 2 經典事件處理：
        // 先宣告一個物件，再透過傳址 (reference) 讓 pollEvent 填充內容
        sf::Event event; 
        while (window.pollEvent(event))
        {
            // 檢查事件類型
            if (event.type == sf::Event::Closed)
            {
                window.close();
            }

            // 範例：按下 Esc 鍵關閉
            if (event.type == sf::Event::KeyPressed)
            {
                if (event.key.code == sf::Keyboard::Escape)
                    window.close();
            }
        }

        window.clear();
        window.draw(shape);
        window.display();
    }

    return 0;
}