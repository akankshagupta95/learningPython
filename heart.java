function Particle() {
    this.position = new Point();
    this.velocity = new Point(); 
    this.accelertion = new Point();
    this.age = 0;
}

Particle.prototype.initialize = function (x, y, dx, dy) {
    this.position.x = x;
    this.position.y = y;
    this.position.x = dx;
    this.position.y = dy;
    this.acceleration.x = dx * settings.particles.effect;
    this.acceleration.y = dy * settings.particles.effect;
    this.age = 0;
};